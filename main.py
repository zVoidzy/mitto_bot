from pyrogram import Client, filters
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
    await message.reply('Benvenuto al bot del MIT!\nIo sono Mitto!')

if __name__ == "__main__": 
    logging.basicConfig(level=logging.INFO)
    client.run()