"""
Domail SMTP Server - Database Connection
"""

import asyncio
import asyncpg
from typing import Optional
from urllib.parse import urlparse

from .config import config


class Database:
    """Async PostgreSQL database connection manager."""

    _pool: Optional[asyncpg.Pool] = None

    @classmethod
    async def get_pool(cls) -> asyncpg.Pool:
        """Get or create the connection pool."""
        if cls._pool is None:
            parsed = urlparse(config.DATABASE_URL)
            cls._pool = await asyncpg.create_pool(
                user=parsed.username,
                password=parsed.password,
                database=parsed.path[1:],  # Remove leading /
                host=parsed.hostname,
                port=parsed.port or 5432,
                min_size=2,
                max_size=10,
            )
        return cls._pool

    @classmethod
    async def close(cls) -> None:
        """Close the connection pool."""
        if cls._pool:
            await cls._pool.close()
            cls._pool = None

    @classmethod
    async def get_temp_address(cls, address: str) -> Optional[dict]:
        """Check if a temp address exists and return its data."""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                'SELECT id, address, "userId" FROM "TempAddress" WHERE address = $1',
                address,
            )
            if row:
                return dict(row)
            return None

    @classmethod
    async def store_email(
        cls,
        temp_address_id: str,
        from_address: str,
        from_name: Optional[str],
        subject: str,
        body_text: Optional[str],
        body_html: Optional[str],
    ) -> str:
        """Store a received email in the database."""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            # Generate a cuid-like ID (simplified version)
            import secrets

            email_id = f"c{secrets.token_hex(12)}"

            await conn.execute(
                """
                INSERT INTO "Email" (id, "tempAddressId", "fromAddress", "fromName", subject, "bodyText", "bodyHtml", "isRead", "receivedAt")
                VALUES ($1, $2, $3, $4, $5, $6, $7, false, NOW())
                """,
                email_id,
                temp_address_id,
                from_address,
                from_name,
                subject,
                body_text,
                body_html,
            )
            return email_id

    @classmethod
    async def store_attachment(
        cls,
        email_id: str,
        filename: str,
        mime_type: str,
        size: int,
        path: str,
    ) -> str:
        """Store an attachment record in the database."""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            import secrets

            attachment_id = f"c{secrets.token_hex(12)}"

            await conn.execute(
                """
                INSERT INTO "Attachment" (id, "emailId", filename, "mimeType", size, path)
                VALUES ($1, $2, $3, $4, $5, $6)
                """,
                attachment_id,
                email_id,
                filename,
                mime_type,
                size,
                path,
            )
            return attachment_id
