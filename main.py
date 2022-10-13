#!/usr/bin/env python3
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from json import load
import logging
from os.path import dirname
from pyrogram.errors import BadRequest  

PATH = dirname(__file__)

tastiera = [
    [InlineKeyboardButton(text='🧑‍💻 Riguardo il MIT', callback_data='Riguardo il MIT'), InlineKeyboardButton(text="👨‍🏫 Studiare al MIT", callback_data="Studiare al MIT")],
    [InlineKeyboardButton(text='🌐 Liceo Meli', url="https://liceomeli.edu.it"), InlineKeyboardButton(text='🌐 I Ragazzi Del MIT', url="http://iragazzidelmit.altervista.org/")],
    [InlineKeyboardButton(text='🔧 Informazioni tecniche', callback_data="Informazioni")]
]

with open("secrets.json", 'r') as secrets:
    segreti = load(secrets)
    api_id = segreti['api_id']
    api_hash = segreti['api_hash']
    bot_token = segreti['bot_token']

with open("pagine.json") as testidata:
    testi = load(testidata)
    pagine = [-1]
    for pagina, testo in testi.items():
        pagine.append(testo) 

app = Client(
    "mitto",
    api_id=api_id,
    api_hash=api_hash,
    bot_token=bot_token
)

@app.on_message(filters.command('start') & filters.private)
async def start(client, message):
    user = message.from_user
    logging.info(f"{user.id} {user.first_name} {user.last_name} (@{user.username}): /start")
    await message.reply_text('👋 Benvenuto al bot del MIT!\n🤖 Io sono Mitto!\n\n⬇ Premi un bottone per iniziare', reply_markup=InlineKeyboardMarkup(tastiera), disable_web_page_preview=True)

@app.on_callback_query()
async def on_callback_query(client, callback):
    if callback.data == "Menu":
        await callback.message.delete()
        await client.send_message(chat_id=callback.message.chat.id, text='👋 Benvenuto al bot del MIT!\n🤖Io sono Mitto!', reply_markup=InlineKeyboardMarkup(tastiera), disable_web_page_preview=True)
    elif callback.data == "Riguardo il MIT":
        bottoni = [
            [InlineKeyboardButton(text='📖 Competenze fornite dal corso', callback_data="Pagina 2")],
            [InlineKeyboardButton(text="🔙 Torna all'inizio", callback_data="Menu")]
        ]
        await callback.message.delete()
        await client.send_photo(chat_id=callback.message.chat.id, photo=f"{PATH}/immagini/BB8.png", caption=pagine[1], reply_markup=InlineKeyboardMarkup(bottoni))
    elif callback.data == "Pagina 2":
        bottoni = [
            [InlineKeyboardButton(text='⬅️ Pagina Precedente', callback_data="Riguardo il MIT")],
            [InlineKeyboardButton(text="🔙 Torna all'inizio", callback_data="Menu")]
        ]
        await callback.message.delete()
        await client.send_photo(chat_id=callback.message.chat.id, photo=f"{PATH}/immagini/Competenze MIT.png", caption=pagine[2], reply_markup=InlineKeyboardMarkup(bottoni))
    elif callback.data == "Studiare al MIT":
        bottoni = [
            [InlineKeyboardButton(text="🔥 Specialità del MIT", callback_data="Pagina 4")],
            [InlineKeyboardButton(text="🔙 Torna all'inizio", callback_data="Menu")]
        ]
        await callback.message.delete()
        await client.send_photo(chat_id=callback.message.chat.id, photo=f"{PATH}/immagini/studiare_al_mit.jpeg", caption=pagine[3], reply_markup=InlineKeyboardMarkup(bottoni))
    elif callback.data == "Pagina 4":
        bottoni = [
            [InlineKeyboardButton(text='⬅️ Pagina Precedente', callback_data="Studiare al MIT")],
            [InlineKeyboardButton(text="🔙 Torna all'inizio", callback_data="Menu")]
        ]
        await callback.message.delete()
        await client.send_photo(chat_id=callback.message.chat.id, photo=f"{PATH}/immagini/apprendimento collaborativo.jpeg", caption=pagine[4], reply_markup=InlineKeyboardMarkup(bottoni))
    elif callback.data == "Informazioni":
        bottoni = [
            [InlineKeyboardButton(text="🔙 Torna all'inizio", callback_data="Menu")]
        ]
        try:
            await callback.edit_message_text(text="❓ Perchè Telegram?\nAbbiamo deciso di usare proprio Telegram al posto di altri servizi di messagistica, anche più utilizzati perchè nessuno di questi è riuscito a eguagliare il livello di supporto che ha Telegram nei confronti dei bot.\n\nPer realizzare questo bot abbiamo usato:\n•🐍 Il linguaggio di programmazione [Python](https://python.org)\n•🔥 La libreria [Pyrogram](https://docs.pyrogram.org), che ha permesso al nostro bot di comunicare con Telegram con facilità", reply_markup=InlineKeyboardMarkup(bottoni), disable_web_page_preview=True)
        except BadRequest:
            pass

if __name__ == "__main__": 
    logging.basicConfig(level=logging.INFO)
    app.run()  
   