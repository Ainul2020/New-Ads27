import os
import telebot
from flask import Flask, request

# আপনার নতুন টোকেন
TOKEN = "8273477552:AAGdSfAB5sg-yqOtlDhTP8ujm0bblaquUto"

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    try:
        # কোনো বাটন ছাড়াই সিম্পল টেক্সট মেসেজ
        bot.send_message(message.chat.id, "বট এখন পুরোপুরি সচল! আমি আপনার মেসেজ পেয়েছি।")
    except Exception as e:
        print(f"Error sending: {e}")

@app.route('/' + TOKEN, methods=['POST'])
def getMessage():
    json_string = request.get_data().decode('utf-8')
    update = telebot.types.Update.de_json(json_string)
    bot.process_new_updates([update])
    return "!", 200

@app.route("/")
def webhook():
    return "Bot is alive!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get('PORT', 5000)))