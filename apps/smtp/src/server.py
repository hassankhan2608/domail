"""
Domail SMTP Server - Main Entry Point
"""

import asyncio
import logging
import signal
import sys

from aiosmtpd.controller import Controller

from .config import config
from .handler import DomailHandler
from .database import Database

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class DomailSMTPServer:
    """Domail SMTP Server wrapper."""

    def __init__(self):
        self.controller = None
        self.running = False

    async def start(self) -> None:
        """Start the SMTP server."""
        # Initialize database connection
        await Database.get_pool()
        logger.info("Database connection pool initialized")

        # Create and start the SMTP controller
        handler = DomailHandler()
        self.controller = Controller(
            handler,
            hostname=config.SMTP_HOST,
            port=config.SMTP_PORT,
            data_size_limit=config.MAX_MESSAGE_SIZE,
        )

        self.controller.start()
        self.running = True

        logger.info(f"SMTP server started on {config.SMTP_HOST}:{config.SMTP_PORT}")
        logger.info(f"Accepting emails for domain: {config.DOMAIL_DOMAIN}")

    async def stop(self) -> None:
        """Stop the SMTP server."""
        if self.controller:
            self.controller.stop()
            logger.info("SMTP server stopped")

        await Database.close()
        logger.info("Database connection closed")

        self.running = False

    async def run_forever(self) -> None:
        """Run the server until interrupted."""
        await self.start()

        # Keep running until stopped
        try:
            while self.running:
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            pass
        finally:
            await self.stop()


def main() -> None:
    """Main entry point."""
    # Check for root privileges (required for port 25)
    if config.SMTP_PORT < 1024 and sys.platform != "win32":
        import os

        if os.geteuid() != 0:
            logger.error(f"Port {config.SMTP_PORT} requires root privileges")
            logger.error("Run with sudo or use a port >= 1024")
            sys.exit(1)

    server = DomailSMTPServer()

    # Handle shutdown signals
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    def shutdown_handler():
        logger.info("Shutdown signal received")
        loop.create_task(server.stop())

    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, shutdown_handler)

    try:
        loop.run_until_complete(server.run_forever())
    except KeyboardInterrupt:
        logger.info("Keyboard interrupt received")
    finally:
        loop.close()


if __name__ == "__main__":
    main()
