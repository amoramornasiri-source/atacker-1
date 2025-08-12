from telethon import TelegramClient
import asyncio
from aiohttp import web

phone_number = "+989115729485"
api_id = 23891573
api_hash = "4dba8ea1b9b441056aa115d1d85c572e"
target = "s-I2m-MmfPwyZTVk"  # لینک گروه بدون https://t.me/+

text_to_send = "خب"

client = TelegramClient('session_session', api_id, api_hash)

async def start_webserver(port: int):
    async def handle(request):
        return web.Response(text="OK")
    app = web.Application()
    app.add_routes([web.get('/', handle)])
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    print(f"Webserver running on port {port}")

async def main():
    port = 8080
    asyncio.create_task(start_webserver(port))

    await client.start(phone=phone_number)
    print(f"Logged in as {phone_number}")

    print(f"شروع ارسال پیام به: {target}")

    while True:
        try:
            await client.send_message(target, text_to_send)
            print("پیام ارسال شد.")
        except Exception as e:
            print(f"خطا در ارسال پیام: {e}")
        await asyncio.sleep(60)

if __name__ == "__main__":
    asyncio.run(main())
