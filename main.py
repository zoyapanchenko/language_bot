import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from google.cloud import translate_v2 as translate

# 1. Налаштування логування (щоб бачити помилки в консолі)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# 2. Шлях до вашого JSON-ключа Google Cloud
# Переконайтеся, що файл лежить у тій же папці, що і цей скрипт
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = "credentials.json"

# Ініціалізація клієнта Google Cloud
translate_client = translate.Client()


async def detect_language_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    try:
        # Виклик Google Cloud API
        result = translate_client.detect_language(user_text)

        lang_code = result['language']  # Код мови (наприклад, 'en', 'uk')
        confidence = result['confidence']  # Впевненість (від 0 до 1)

        # Відповідь користувачу
        await update.message.reply_text(
            f"🔍 Аналіз тексту: \"{user_text}\"\n\n"
            f"🌍 Виявлена мова: {lang_code.upper()}\n"
            f"📊 Впевненість: {confidence * 100:.1f}%"
        )
    except Exception as e:
        await update.message.reply_text(f"Помилка при зверненні до Google Cloud: {e}")


if __name__ == '__main__':
    TOKEN = "8540417196:AAEhPafYmX4fl82iXtMtrwWebTSogWO0gQk"

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), detect_language_handler))

    print("Бот запущений і чекає на повідомлення...")
    app.run_polling()