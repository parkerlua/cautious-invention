import logging

from telegram import Update
from telegram.ext import Application

from config import BOT_TOKEN
from handlers import HANDLERS

logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handlers(HANDLERS)
    print("Mm helper running.")
    app.run_polling(allowed_updates=[Update.MESSAGE])


if __name__ == "__main__":
    main()
