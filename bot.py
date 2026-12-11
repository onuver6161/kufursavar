import telebot
import re
import os
from threading import Thread
from flask import Flask

#Render'ın botu uyanık tutması için minik web sunucusu
app = Flask('')

@app.route('/')
def home():
return "KufurSavarBot 7/24 aktif!"

def run():
app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

def keep_alive():
t = Thread(target=run)
t.start()

#Bot ayarları
TOKEN = "9002787774:AAGvGvaBlItbxndAy5g0MI2k_OTmAB2BvTM"
bot = telebot.TeleBot(TOKEN)

YASAKLI_KELIMELER = [
"am",
"sik",
"oc",
"oe"
"amcik"
"orospu"
"sex"
"sikiş"
"oç"
"amk"
]

@bot.message_handler(func=lambda message: True)
def mesaj_kontrol(message):
if message.chat.type not in ["group", "supergroup"] or not message.text:
return

mesaj_metni = message.text.lower()

for kelime in YASAKLI_KELIMELER:
    if re.search(rf"\b{re.escape(kelime)}", mesaj_metni):
        try:
            bot.delete_message(message.chat.id, message.message_id)
            kullanici_adi = message.from_user.first_name
            bot.send_message(
                message.chat.id, 
                f"⚠️ **{kullanici_adi}**, bu grupta argo ve küfür kullanmak yasaktır! Mesajın silindi.",
                parse_mode="Markdown"
            )
        except Exception as e:
            print(f"Hata: {e}")
        break
keep_alive()
print("KüfürSavarBot 7/24 çalışmaya başladı...")
bot.infinity_polling()
