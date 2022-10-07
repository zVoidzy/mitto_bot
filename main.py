from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from json import load
import logging

with open("secrets.json", 'r') as secrets:
    segreti = load(secrets)
    api_id = segreti['api_id']
    api_hash = segreti['api_hash']
    bot_token = segreti['bot_token']

client = Client(
    "mitto",
    api_id=api_id,
    api_hash=api_hash,
    bot_token=bot_token
)

@client.on_message(filters.command('start') & filters.private)
async def start(client, message):
    tastiera = [
        [InlineKeyboardButton(text='🌐 Liceo Meli', url="https://liceomeli.edu.it"), InlineKeyboardButton(text='🌐 I Ragazzi Del MIT', url="http://iragazzidelmit.altervista.org/")]
    ]
    await message.reply_text('👋 Benvenuto al bot del MIT!\n🤖Io sono Mitto!', reply_markup=InlineKeyboardMarkup(tastiera), disable_web_page_preview=True)

if __name__ == "__main__": 
    logging.basicConfig(level=logging.INFO)
    client.run()    