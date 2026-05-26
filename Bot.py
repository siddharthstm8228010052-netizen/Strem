import telebot
import requests

# Aapka bot token
BOT_TOKEN = "8563949088:AAEsYX1mzuYyWu-m1wftrHMZxv3iYLAYH5Q"

bot = telebot.TeleBot(BOT_TOKEN)

TORRENTIO_API = "https://torrentio.strem.fun/providers=yts,eztv,rarbg,glodls,kickasstorrents/stream/movie/"

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "👋 Hello! Kisi bhi movie ka IMDB ID dalo (e.g., tt1517268) aur main uske direct streaming links nikal kar doonga bina kisi Ads ke!")

@bot.message_handler(func=lambda message: True)
def fetch_streams(message):
    imdb_id = message.text.strip()
    
    if not imdb_id.startswith("tt"):
        bot.reply_to(message, "❌ Bhai, abhi ke liye sirf IMDB ID dalo (Jaise: tt1517268).")
        return

    bot.reply_to(message, "🔍 Torrentio se links dhoodh raha hoon...")

    try:
        url = f"{TORRENTIO_API}{imdb_id}.json"
        response = requests.get(url).json()

        if "streams" in response and len(response["streams"]) > 0:
            reply_text = "🍿 **No-Ad Free Links Found:**\n\n"
            for index, stream in enumerate(response["streams"][:5]):
                title = stream.get("title", "Unknown Quality")
                info_hash = stream.get("infoHash")
                clean_title = title.split("\n")[0]
                
                reply_text += f"🎬 **Link {index+1}:** {clean_title}\n"
                reply_text += f"🔗 `magnet:?xt=urn:btih:{info_hash}`\n\n"
            bot.reply_to(message, reply_text, parse_mode="Markdown")
        else:
            bot.reply_to(message, "😢 Koi stream link nahi mila.")
    except Exception as e:
        bot.reply_to(message, "❌ Kuch error aa gayi.")

print("Bot is running...")
bot.infinity_polling()
