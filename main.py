import os
import threading
from flask import Flask
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اهلا بيك في بوت سهرة 🎶\nاكتب /play + اسم الاغنية\nمثال: /play 【entity-عمرو دياب¦canonical_name=عمرو دياب】 تملي معاك")

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("اكتب اسم الاغنية بعد /play")
        return
    query = " ".join(context.args)
    await update.message.reply_text(f"بدور على: {query} ... 🎧")
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'quiet': True,
        'outtmpl': 'song.%(ext)s',
        'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3',}],
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{query}", download=True)
            title = info['entries'][0]['title']
        await update.message.reply_audio(audio=open('song.mp3', 'rb'), title=title, caption=f"🎵 {title}")
        os.remove('song.mp3')
    except:
        await update.message.reply_text("حصل مشكلة، جرب اغنية تانية")

def run_bot():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play", play))
    app.run_polling()

threading.Thread(target=run_bot).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)
