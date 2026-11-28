import os
import json
import random
import asyncio
import html
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from pyrogram import Client
from pyrogram.raw import functions
from pyrogram.errors import FloodWait, RPCError
import config
import socket
from aiogram.client.session.aiohttp import AiohttpSession



class LocalState:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.data = self._load()

    def _load(self) -> dict:
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        return {
            "watch": {},       
            "issued": {},      
            "checked": {},     
            "available": [],   
        }

    def save(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def add_all(self, col: str):
        self.data["watch"][col] = []
        self.save()

    def add_nums(self, col: str, nums: list[int]):
        existing = set(self.data["watch"].get(col, []))
        existing.update(nums)
        self.data["watch"][col] = sorted(existing)
        self.save()

    def remove(self, col: str):
        self.data["watch"].pop(col, None)
        self.save()
    def remove_all(self):
        self.data["watch"] = {}
        self.save()


    def update_issued(self, col: str, count: int):
        old = self.data["issued"].get(col, 0)
        if count > old:
            self.data["issued"][col] = count
            if col not in self.data["checked"]:
                self.data["checked"][col] = count
            self.save()

    def mark_checked(self, col: str, num: int):
        old = self.data["checked"].get(col, 0)
        if num > old:
            self.data["checked"][col] = num
            self.save()

    def get_target_slugs(self) -> list[str]:
        targets = []
        for col, specific_nums in list(self.data["watch"].items()):
            issued = self.data["issued"].get(col, 0)
            checked = self.data["checked"].get(col, 0)
            if issued == 0:
                continue

            if not specific_nums:
                
                end_num = min(issued, checked + 15)
                for n in range(checked + 1, end_num + 1):
                    targets.append(f"{col}-{n}")
            else:
                
                remaining = []
                for num in specific_nums:
                    if num <= issued:
                        targets.append(f"{col}-{num}")
                    else:
                        remaining.append(num)
                if len(remaining) != len(specific_nums):
                    self.data["watch"][col] = remaining
                    self.save()
        return targets


state = LocalState(config.STATE_FILE)
session = AiohttpSession()
session._connector_init["family"] = socket.AF_INET
session._connector_init["ssl"] = False  # если VPN подменяет SSL-сертификат
bot = Bot(token=config.BOT_TOKEN, session=session)
dp = Dispatcher()
userbot = Client(
    name=config.SESSION_NAME,
    api_id=config.API_ID,
    api_hash=config.API_HASH,
)



def parse_gift_attributes(gift_obj) -> dict:
    attrs = {
        "model": "—", "model_rarity": "?",
        "backdrop": "—", "backdrop_rarity": "?",
        "pattern": "—", "pattern_rarity": "?",
    }
    for attr in getattr(gift_obj, "attributes", []):
        attr_type = type(attr).__name__
        name = getattr(attr, "name", "—")
        permille = getattr(attr, "rarity_permille", None)
        pct = round(permille / 10, 2) if permille is not None else "?"

        if "Model" in attr_type:
            attrs["model"], attrs["model_rarity"] = name, pct
        elif "Backdrop" in attr_type:
            attrs["backdrop"], attrs["backdrop_rarity"] = name, pct
        elif "Pattern" in attr_type:
            attrs["pattern"], attrs["pattern_rarity"] = name, pct
    return attrs


@dp.message(Command("start", "help"))
async def cmd_help(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    await message.answer(
        "🤖 **Команды управления:**\n\n"
        "• `/check PlushPepe` — проверка коллекции(жива или нет)\n"
        "• `/watch_all PlushPepe` — следить за всеми новыми номерами\n"
        "• `/watch_nums PlushPepe 777,1000` — следить за конкретными номерами\n"
        "• `/unwatch PlushPepe` — убрать коллекцию\n"
        "• `/unwatch_all` — очистить сразу весь список отслеживания\n"
        "• `/status` — активные фильтры",
        parse_mode="Markdown",
    )





@dp.message(Command("check"))
async def cmd_check(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    parts = message.text.split()
    if len(parts) < 2:
        return await message.answer("Формат: <code>/check HomemadeCake</code>", parse_mode="HTML")

    col = parts[1].strip()
    try:
        probe = await userbot.invoke(
            functions.payments.GetUniqueStarGift(slug=f"{col}-1")
        )
        gift_obj = getattr(probe, "gift", None)
        issued = getattr(gift_obj, "availability_issued", 0)
        total = getattr(gift_obj, "availability_total", 0)
        status = "🟢 Активна (есть куда улучшать)" if total and issued < total else "🔒 Лимит исчерпан"
        await message.answer(
            f"🔎 <b>{col}</b>\n"
            f"Прокачано: <code>{issued}</code> из <code>{total}</code>\n"
            f"Статус: {status}",
            parse_mode="HTML",
        )
    except RPCError as e:
        await message.answer(f"❌ Коллекция <code>{col}</code> не найдена ({e})", parse_mode="HTML")


@dp.message(Command("watch_all"))
async def cmd_watch_all(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    parts = message.text.split()
    if len(parts) < 2:
        return await message.answer("Формат: `/watch_all PlushPepe`", parse_mode="Markdown")
    col = parts[1].strip()
    state.add_all(col)
    await message.answer(f"✅ Слежу за **всеми** новыми номерами `{col}`", parse_mode="Markdown")


@dp.message(Command("watch_nums"))
async def cmd_watch_nums(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    parts = message.text.split()
    if len(parts) < 3:
        return await message.answer("Формат: `/watch_nums PlushPepe 777,1000`", parse_mode="Markdown")
    col = parts[1].strip()
    nums = [int(x) for x in parts[2].split(",") if x.strip().isdigit()]
    state.add_nums(col, nums)
    await message.answer(f"🎯 Слежу для `{col}` за номерами: `{nums}`", parse_mode="Markdown")


@dp.message(Command("unwatch"))
async def cmd_unwatch(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    parts = message.text.split()
    if len(parts) < 2:
        return await message.answer("Формат: `/unwatch PlushPepe`", parse_mode="Markdown")
    col = parts[1].strip()
    state.remove(col)
    await message.answer(f"🗑 Коллекция `{col}` удалена.", parse_mode="Markdown")

@dp.message(Command("unwatch_all"))
async def cmd_unwatch_all(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    count = len(state.data.get("watch", {}))
    if count == 0:
        return await message.answer("Активных коллекций и так нет.")
    state.remove_all()
    await message.answer(f"🗑 Снято отслеживание со всех коллекций ({count} шт.).")

@dp.message(Command("status"))
async def cmd_status(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        return
    watch = state.data.get("watch", {})
    if not watch:
        return await message.answer("Активных фильтров нет.")
    lines = ["📊 **Активные фильтры:**\n"]
    for col, nums in watch.items():
        issued = state.data["issued"].get(col, 0)
        total = state.data.get("total", {}).get(col, 0)
        status_mark = "🔒 (лимит исчерпан)" if total and issued >= total else "🟢 (активна)"
        mode = f"номера {nums}" if nums else "все подряд"
        lines.append(f"• `{col}` [{issued}/{total}] {status_mark} — **{mode}**")
    await message.answer("\n".join(lines), parse_mode="Markdown")




async def monitor_loop():
    while True:
        try:
            watched_cols = list(state.data.get("watch", {}).keys())

                        # --- ШАГ 1: узнаем актуальный счетчик и лимит коллекции ---
            for col in watched_cols:
                try:
                    probe = await userbot.invoke(
                        functions.payments.GetUniqueStarGift(slug=f"{col}-1")
                    )
                    gift_obj = getattr(probe, "gift", None)
                    issued = getattr(gift_obj, "availability_issued", 0)
                    total = getattr(gift_obj, "availability_total", 0)
                    print(f"[Probe] {col}: выпущено {issued} из {total}")

                    if issued:
                        state.update_issued(col, issued)
                        state.data.setdefault("total", {})[col] = total
                        state.save()
                    await asyncio.sleep(random.uniform(1.5, 2.5))
                except RPCError as e:
                    print(f"[Probe Error] Не найдена коллекция {col}: {e}")


            # --- ШАГ 2: парсим новые или целевые номера ---
            targets = state.get_target_slugs()
            for slug in targets:
                try:
                    gift_res = await userbot.invoke(
                        functions.payments.GetUniqueStarGift(slug=slug)
                    )

                    # --- ВОТ СЮДА ВСТАВЛЯЕМ РАЗБОР ВЛАДЕЛЬЦА ---
                    gift_obj = getattr(gift_res, "gift", None)
                    users = getattr(gift_res, "users", [])
                    chats = getattr(gift_res, "chats", [])

                    owner_username = getattr(users[0], "username", None) if users else None
                    owner_id = getattr(users[0], "id", None) if users else None

                    if owner_username:
                        user_tag = f"@{html.escape(owner_username)}"
                    elif owner_id:
                        user_tag = f"ID: <code>{owner_id}</code> (нет юзернейма)"
                    elif chats:
                        c_title = html.escape(getattr(chats[0], "title", "Канал"))
                        c_user = getattr(chats[0], "username", None)
                        user_tag = f"📢 Канал: {c_title}" + (f" (@{c_user})" if c_user else "")
                    elif getattr(gift_obj, "owner_address", None):
                        addr = gift_obj.owner_address
                        user_tag = f"💎 TON-кошелек: <code>{addr[:6]}...{addr[-4:]}</code>"
                    elif getattr(gift_obj, "owner_name", None):
                        user_tag = f"🕵️ Скрыт ({html.escape(gift_obj.owner_name)})"
                    else:
                        user_tag = "🕵️ Скрытый владелец"
                    # --- КОНЕЦ БЛОКА РАЗБОРА ВЛАДЕЛЬЦА ---

                    attrs = parse_gift_attributes(gift_obj)

                    text = (
                        f"🎁 <b>Новое улучшение: {html.escape(slug)}</b>\n\n"
                        f"👤 <b>Владелец:</b> {user_tag}\n"
                        f"🎨 <b>Модель:</b> <code>{html.escape(str(attrs['model']))} ({attrs['model_rarity']}%)</code>\n"
                        f"🖼 <b>Фон:</b> <code>{html.escape(str(attrs['backdrop']))} ({attrs['backdrop_rarity']}%)</code>\n"
                        f"✨ <b>Узор:</b> <code>{html.escape(str(attrs['pattern']))} ({attrs['pattern_rarity']}%)</code>\n\n"
                        f"🔗 <a href='https://t.me{slug}'>Открыть NFT в Telegram</a>"
                    )
                    await bot.send_message(config.ADMIN_ID, text, parse_mode="HTML")

                    col, num = slug.split("-")
                    state.mark_checked(col, int(num))

                    await asyncio.sleep(random.uniform(2.5, 4.5))

                except RPCError as e:
                    print(f"[RPCError на {slug}] {e}")
                    col, num = slug.split("-")
                    state.mark_checked(col, int(num))

        
                    

        except FloodWait as e:
            print(f"[FloodWait] Спим {e.value} сек.")
            await asyncio.sleep(e.value + 5)
        except Exception as e:
            print(f"[Ошибка цикла] {e}")

        sleep_time = random.uniform(60.0, 90.0)
        print(f"[Монитор] Проверка завершена. Следующая через {sleep_time:.1f} сек.")
        await asyncio.sleep(sleep_time)



async def main():
    await userbot.start()
    print("✅ Юзербот запущен")
    asyncio.create_task(monitor_loop())
    print("✅ Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())