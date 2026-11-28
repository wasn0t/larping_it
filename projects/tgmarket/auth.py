import asyncio
from pyrogram import Client
import config


async def main():
    app = Client(
        name=config.SESSION_NAME,
        api_id=config.API_ID,
        api_hash=config.API_HASH,
    )
    await app.start()
    me = await app.get_me()
    print(f"✅ Успешный вход: {me.first_name} (@{me.username})")
    await app.stop()


if __name__ == "__main__":
    asyncio.run(main())
