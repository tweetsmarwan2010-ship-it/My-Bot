import os
from telegram import Update
from telegram.ext import ContextTypes
from google import genai

# تهيئة عميل gemini
# تأكد أن مفتاح API مضبوط في Render
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    user_text = update.message.text.strip()

    await update.message.chat.send_action("typing")

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text,
        )
        answer = response.text
    except Exception as e:
        answer = "صار خلل، جرب بعد قليل."

    # إذا كانت الإجابة طويلة، قسمها لرسائل
    for i in range(0, len(answer), 3800):

        await update.message.reply_text(answer[i:i+3800])

