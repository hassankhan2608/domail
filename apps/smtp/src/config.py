"""
Domail SMTP Server Configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """SMTP Server configuration loaded from environment variables."""

    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "postgresql://domail:domail@localhost:5432/domail"
    )

    # SMTP Server
    SMTP_HOST: str = os.getenv("SMTP_HOST", "0.0.0.0")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "25"))

    # Domain
    DOMAIL_DOMAIN: str = os.getenv("DOMAIL_DOMAIN", "domail.local")

    # Attachment Storage
    ATTACHMENT_STORAGE_PATH: str = os.getenv(
        "ATTACHMENT_STORAGE_PATH", "./storage/attachments"
    )

    # Limits
    MAX_MESSAGE_SIZE: int = int(
        os.getenv("MAX_MESSAGE_SIZE", str(25 * 1024 * 1024))
    )  # 25MB


config = Config()
