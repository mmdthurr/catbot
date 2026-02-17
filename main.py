from telegram import Update
from telegram.ext import ApplicationBuilder, InlineQueryHandler, CommandHandler, ContextTypes
from telegram import InlineQueryResultPhoto
from uuid import uuid4
import random


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("hi")


async def cat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_photo(f"https://cataas.com/cat?{random.randrange(1000000)}")


async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    photo_url = f"https://cataas.com/cat?d={random.randrange(1000000)}"

    results = [
        InlineQueryResultPhoto(
            id="1",
            photo_url=photo_url,
            thumbnail_url=photo_url
        ),
    ]

    await update.inline_query.answer(results)


def main() -> None:
    app = ApplicationBuilder().token(
        "TOKEN").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cat", cat))
    app.add_handler(InlineQueryHandler(inline_query))

    app.run_polling()


if __name__ == "__main__":
    main()
