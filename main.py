
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Moris AI Partner запущен! 🚀\n\n"
        "Команда:\n"
        "/draft название бизнеса | ниша\n\n"
        "Я подготовлю предложение для потенциального клиента."
    )


async def draft(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)

    if "|" not in text:
        await update.message.reply_text(
            "Формат:\n/draft Название | Ниша"
        )
        return

    name, niche = [x.strip() for x in text.split("|", 1)]

    message = (
        f"Здравствуйте! Увидел ваш бизнес «{name}».\n\n"
        f"Занимаюсь созданием сайтов и Telegram-ботов "
        f"для бизнеса в сфере «{niche}».\n"
        "Могу предложить решение, которое поможет "
        "удобнее представить ваши услуги клиентам.\n\n"
        "Буду рад обсудить, если вам это актуально!"
    )

    await update.message.reply_text(
        "Черновик предложения (пока никуда не отправлен):\n\n"
        + message
    )


def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("draft", draft))
    app.run_polling()


if __name__ == "__main__":
    main()
  
