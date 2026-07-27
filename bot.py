import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from google import genai

# Logging active කිරීම
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# ⚠️ ඔයාගේ Tokens මෙතනට ඇතුලත් කරන්න
TELEGRAM_TOKEN = "8832340319:AAEhlpkZ6Fh1ftliCQitt2hekFlbbKDJrdM"
GEMINI_API_KEY = "AQ.Ab8RN6IpVlOuSddQe1YUGFPQGtebRAwKL6athrescf3iUZWDPA"

# Gemini Client එක සකස් කිරීම
client = genai.Client(api_key=GEMINI_API_KEY)

# /start command එකට ලැබෙන පිළිතුර
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("හලෝ! මම Gemini AI Bot. ඔයාට අවශ්‍ය ඕනෑම දෙයක් මගෙන් අහන්න.")

# Message එකක් ආවම Gemini හරහා උත්තර දීම
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    
    # Bot 'typing...' ලෙස පෙන්වීම
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    
    try:
        # Gemini AI එකෙන් පිළිතුර ලබා ගැනීම
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text
        )
        await update.message.reply_text(response.text)
    except Exception as e:
        logging.error(f"Error: {e}")
        await update.message.reply_text("පොඩි සිස්ටම් දෝෂයක් ආවා. කරුණාකර නැවත උත්සාහ කරන්න.")

def main():
    # Telegram Application එක start කිරීම
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Commands සහ Messages handle කිරීම
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Bot එක Run කිරීම
    print("Bot එක වැඩ...")
    application.run_polling()

if __name__ == '__main__':
    main()
