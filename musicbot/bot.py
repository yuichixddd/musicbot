import os
import subprocess
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8886685360:AAE3k_tGmnFrwmbTnyfisoNKJKIcqlXBRaw"  # ← ВСТАВЬ СВОЙ ТОКЕН!

app = Application.builder().token(TOKEN).build()
os.makedirs("downloads", exist_ok=True)

def download_audio(query):
    try:
        cmd = ["yt-dlp", f"ytsearch1:{query}", "--extract-audio",
               "--audio-format", "mp3", "--audio-quality", "0",
               "--output", "downloads/%(title)s.%(ext)s", "--no-playlist"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            return None
        files = os.listdir("downloads")
        return os.path.join("downloads", files[0]) if files else None
    except:
        return None

async def start(update: Update, context):
    await update.message.reply_text("🎵 Привет! Отправь название трека.")

async def search(update: Update, context):
    query = update.message.text
    msg = await update.message.reply_text(f"🔍 Ищу: {query}...")
    audio = download_audio(query)
    if not audio:
        await msg.edit_text("❌ Не найдено")
        return
    with open(audio, 'rb') as f:
        await update.message.reply_audio(audio=f)
    os.remove(audio)
    await msg.edit_text("✅ Готово!")

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search))
print("✅ Бот запущен!")
app.run_polling()