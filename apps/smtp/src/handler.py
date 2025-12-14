"""
Domail SMTP Server - Email Handler
"""

import os
import logging
from email import message_from_bytes
from email.message import Message
from email.utils import parseaddr
from typing import Optional, Tuple
import secrets

from aiosmtpd.smtp import Envelope, Session, SMTP

from .config import config
from .database import Database

logger = logging.getLogger(__name__)


class DomailHandler:
    """SMTP handler for receiving and processing emails."""

    async def handle_RCPT(
        self,
        server: SMTP,
        session: Session,
        envelope: Envelope,
        address: str,
        rcpt_options: list,
    ) -> str:
        """Validate recipient address before accepting."""
        # Check if the domain matches our configured domain
        if not address.lower().endswith(f"@{config.DOMAIL_DOMAIN.lower()}"):
            logger.warning(f"Rejected email to foreign domain: {address}")
            return f"550 We do not relay to {address}"

        # Check if the temp address exists in our database
        temp_address = await Database.get_temp_address(address.lower())
        if not temp_address:
            logger.warning(f"Rejected email to non-existent address: {address}")
            return f"550 User not found: {address}"

        envelope.rcpt_tos.append(address)
        return "250 OK"

    async def handle_DATA(
        self,
        server: SMTP,
        session: Session,
        envelope: Envelope,
    ) -> str:
        """Process and store received email."""
        try:
            # Parse the email
            msg = message_from_bytes(envelope.content)

            # Extract sender information
            from_header = msg.get("From", "")
            from_name, from_address = parseaddr(from_header)
            if not from_address:
                from_address = str(envelope.mail_from)

            # Extract subject
            subject = msg.get("Subject", "(No Subject)")

            # Extract body content
            body_text, body_html = self._extract_body(msg)

            # Process each recipient
            for rcpt in envelope.rcpt_tos:
                temp_address = await Database.get_temp_address(rcpt.lower())
                if not temp_address:
                    continue

                # Store the email
                email_id = await Database.store_email(
                    temp_address_id=temp_address["id"],
                    from_address=from_address,
                    from_name=from_name if from_name else None,
                    subject=subject,
                    body_text=body_text,
                    body_html=body_html,
                )

                # Process attachments
                await self._process_attachments(msg, email_id)

                logger.info(f"Stored email {email_id} for {rcpt}")

            return "250 Message accepted for delivery"

        except Exception as e:
            logger.error(f"Error processing email: {e}")
            return "451 Temporary failure, please retry"

    def _extract_body(self, msg: Message) -> Tuple[Optional[str], Optional[str]]:
        """Extract plain text and HTML body from email message."""
        body_text = None
        body_html = None

        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition", ""))

                # Skip attachments
                if "attachment" in content_disposition:
                    continue

                try:
                    payload = part.get_payload(decode=True)
                    if payload:
                        charset = part.get_content_charset() or "utf-8"
                        decoded = payload.decode(charset, errors="replace")

                        if content_type == "text/plain" and not body_text:
                            body_text = decoded
                        elif content_type == "text/html" and not body_html:
                            body_html = decoded
                except Exception as e:
                    logger.warning(f"Failed to decode part: {e}")
        else:
            content_type = msg.get_content_type()
            try:
                payload = msg.get_payload(decode=True)
                if payload:
                    charset = msg.get_content_charset() or "utf-8"
                    decoded = payload.decode(charset, errors="replace")

                    if content_type == "text/plain":
                        body_text = decoded
                    elif content_type == "text/html":
                        body_html = decoded
            except Exception as e:
                logger.warning(f"Failed to decode body: {e}")

        return body_text, body_html

    async def _process_attachments(self, msg: Message, email_id: str) -> None:
        """Extract and store email attachments."""
        if not msg.is_multipart():
            return

        for part in msg.walk():
            content_disposition = str(part.get("Content-Disposition", ""))

            if "attachment" not in content_disposition:
                continue

            filename = part.get_filename()
            if not filename:
                continue

            try:
                payload = part.get_payload(decode=True)
                if not payload:
                    continue

                # Generate unique filename
                ext = os.path.splitext(filename)[1]
                unique_filename = f"{secrets.token_hex(16)}{ext}"

                # Ensure storage directory exists
                os.makedirs(config.ATTACHMENT_STORAGE_PATH, exist_ok=True)

                # Save file
                file_path = os.path.join(
                    config.ATTACHMENT_STORAGE_PATH, unique_filename
                )
                with open(file_path, "wb") as f:
                    f.write(payload)

                # Store attachment record
                await Database.store_attachment(
                    email_id=email_id,
                    filename=filename,
                    mime_type=part.get_content_type(),
                    size=len(payload),
                    path=unique_filename,
                )

                logger.info(f"Stored attachment {filename} for email {email_id}")

            except Exception as e:
                logger.error(f"Failed to process attachment {filename}: {e}")
