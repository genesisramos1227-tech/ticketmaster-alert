import asyncio
from telegram import Bot

BOT_TOKEN = "8782695100:AAGseqrv0-rDN_Ndnl2TC71EKhHBquv6gP0"
CHAT_ID = "1777214555"

bot = Bot(token=BOT_TOKEN)

async def enviar_mensaje():
    await bot.send_message(
        chat_id=CHAT_ID,
        text="🚨 El bot de Ticketmaster ya funciona 😭"
    )

asyncio.run(enviar_mensaje())
