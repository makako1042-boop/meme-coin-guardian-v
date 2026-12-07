import logging
import os

from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler

from telegram_bot import help_command, start_command, stop_command, status_command

load_dotenv()
logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    admin_id = os.getenv("ADMIN_TELEGRAM_ID", "").strip()
    if not token:
        raise RuntimeError("Manca TELEGRAM_BOT_TOKEN.")
    if not admin_id.isdigit():
        raise RuntimeError("ADMIN_TELEGRAM_ID deve essere il tuo ID Telegram numerico.")

    app = Application.builder().token(token).build()
    app.bot_data["admin_id"] = int(admin_id)
    app.bot_data["scanner_task"] = None
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("stop", stop_command))
    app.add_handler(CommandHandler("status", status_command))
    app.add_handler(CommandHandler("help", help_command))
    logger.info("Meme Coin Guardian avviato.")
    app.run_polling(allowed_updates=["message"])


if __name__ == "__main__":
    main()
