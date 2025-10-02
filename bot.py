# bot.py
# Простой Telegram-бот (aiogram 2.x) — UK / US glossary, озвучка через gTTS.
# Замените API_TOKEN на токен от @BotFather

import os
import random
import logging
import tempfile
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from gtts import gTTS

logging.basicConfig(level=logging.INFO)

API_TOKEN = "8438485983:AAGUn94E_b08jROupEDgObtErmODLvqCahw"  # 

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Небольшой глоссарий — ключи (по которым можно искать)
words = {
    "apartment": {
        "meaning": "квартира",
        "uk": {"word": "flat", "ipa": "flæt", "desc": "квартира (брит.)"},
        "us": {"word": "apartment", "ipa": "əˈpɑːrt.mənt", "desc": "квартира (амер.)"}
    },
    "truck": {
        "meaning": "грузовой автомобиль",
        "uk": {"word": "lorry", "ipa": "ˈlɒr.i", "desc": "грузовик (брит.)"},
        "us": {"word": "truck", "ipa": "trʌk", "desc": "грузовик (амер.)"}
    },
    "cookie": {
        "meaning": "печенье",
        "uk": {"word": "biscuit", "ipa": "ˈbɪs.kɪt", "desc": "печенье (брит.)"},
        "us": {"word": "cookie", "ipa": "ˈkʊk.i", "desc": "печенье (амер.)"}
    },
    "fries": {
        "meaning": "жареная картошка",
        "uk": {"word": "chips", "ipa": "tʃɪps", "desc": "фри/чипсы (брит.)"},
        "us": {"word": "fries", "ipa": "fraɪz", "desc": "фри (амер.)"}
    },
    "elevator": {
        "meaning": "лифт",
        "uk": {"word": "lift", "ipa": "lɪft", "desc": "лифт (брит.)"},
        "us": {"word": "elevator", "ipa": "ˈel.ə.veɪ.tər", "desc": "лифт (амер.)"}
    },
    "sidewalk": {
        "meaning": "тротуар",
        "uk": {"word": "pavement", "ipa": "ˈpeɪv.mənt", "desc": "тротуар (брит.)"},
        "us": {"word": "sidewalk", "ipa": "ˈsaɪd.wɔːk", "desc": "тротуар (амер.)"}
    },
    "vacation": {
        "meaning": "отпуск",
        "uk": {"word": "holiday", "ipa": "ˈhɒl.ə.deɪ", "desc": "отпуск (брит.)"},
        "us": {"word": "vacation", "ipa": "veɪˈkeɪ.ʃən", "desc": "отпуск (амер.)"}
    },
    "trousers": {
        "meaning": "штаны",
        "uk": {"word": "trousers", "ipa": "ˈtraʊ.zəz", "desc": "штаны (брит.)"},
        "us": {"word": "pants", "ipa": "pænts", "desc": "штаны (амер.)"}
    },
    "nappy": {
        "meaning": "подгузник",
        "uk": {"word": "nappy", "ipa": "ˈnæp.i", "desc": "подгузник (брит.)"},
        "us": {"word": "diaper", "ipa": "ˈdaɪ.pər", "desc": "подгузник (амер.)"}
    },
    "boot": {
        "meaning": "багажник машины",
        "uk": {"word": "boot", "ipa": "buːt", "desc": "багажник (брит.)"},
        "us": {"word": "trunk", "ipa": "trʌŋk", "desc": "багажник (амер.)"}
    },
    "petrol": {
        "meaning": "бензин",
        "uk": {"word": "petrol", "ipa": "ˈpe.trəl", "desc": "бензин (брит.)"},
        "us": {"word": "gas", "ipa": "ɡæs", "desc": "бензин (амер.)"}
    },
    "chemist": {
        "meaning": "аптека",
        "uk": {"word": "chemist", "ipa": "ˈkem.ɪst", "desc": "аптека (брит.)"},
        "us": {"word": "drugstore", "ipa": "ˈdrʌɡ.stɔːr", "desc": "аптека (амер.)"}
    },
    "post": {
        "meaning": "почта",
        "uk": {"word": "post", "ipa": "pəʊst", "desc": "почта (брит.)"},
        "us": {"word": "mail", "ipa": "meɪl", "desc": "почта (амер.)"}
    },
    "color": {
        "meaning": "правописание 'цвет'",
        "uk": {"word": "colour", "ipa": "ˈkʌl.ər", "desc": "colour (-our, брит.)"},
        "us": {"word": "color", "ipa": "ˈkʌl.ər", "desc": "color (-or, амер.)"}
    },
    "theatre": {
        "meaning": "правописание 'театр'",
        "uk": {"word": "theatre", "ipa": "ˈθɪə.tər", "desc": "theatre (-re, брит.)"},
        "us": {"word": "theater", "ipa": "ˈθiː.ə.tər", "desc": "theater (-er, амер.)"}
    },
    "queue": {
        "meaning": "очередь",
        "uk": {"word": "queue", "ipa": "kjuː", "desc": "очередь (брит.)"},
        "us": {"word": "line", "ipa": "laɪn", "desc": "очередь (амер.)"}
    },
    "torch": {
        "meaning": "фонарь",
        "uk": {"word": "torch", "ipa": "tɔːtʃ", "desc": "фонарь (брит.)"},
        "us": {"word": "flashlight", "ipa": "ˈflæʃ.laɪt", "desc": "фонарь (амер.)"}
    },
    "trainers": {
        "meaning": "кроссовки",
        "uk": {"word": "trainers", "ipa": "ˈtreɪ.nərz", "desc": "кроссовки (брит.)"},
        "us": {"word": "sneakers", "ipa": "ˈsniː.kərz", "desc": "кроссовки (амер.)"}
    },
    "mobile": {
        "meaning": "мобильный телефон",
        "uk": {"word": "mobile phone", "ipa": "ˈməʊ.baɪl fəʊn", "desc": "мобильный (брит.)"},
        "us": {"word": "cell phone", "ipa": "sel fəʊn", "desc": "мобильный (амер.)"}
    },
    "shop": {
        "meaning": "магазин",
        "uk": {"word": "shop", "ipa": "ʃɒp", "desc": "магазин (брит.)"},
        "us": {"word": "store", "ipa": "stɔːr", "desc": "магазин (амер.)"}
    },
    "bonnet": {
        "meaning": "капот",
        "uk": {"word": "bonnet", "ipa": "ˈbɒn.ɪt", "desc": "капот (брит.)"},
        "us": {"word": "hood", "ipa": "hʊd", "desc": "капот (амер.)"}
    },
    "maths": {
        "meaning": "математика (предмет)",
        "uk": {"word": "maths", "ipa": "mæθs", "desc": "математика (брит.)"},
        "us": {"word": "math", "ipa": "mæθ", "desc": "математика (амер.)"}
    },
    "bill": {
        "meaning": "счёт в ресторане",
        "uk": {"word": "bill", "ipa": "bɪl", "desc": "счёт (брит.)"},
        "us": {"word": "check", "ipa": "tʃek", "desc": "счёт (амер.)"}
    }
}

# helper: ищем по ключу или по сами вариантам (uk/us)
def find_entry(q: str):
    s = q.lower().strip()
    # сначала ключи словаря
    if s in words:
        return words[s]
    # затем — сравниваем с буквой каждого варианта
    for key, entry in words.items():
        ukw = entry["uk"]["word"].lower()
        usw = entry["us"]["word"].lower()
        if s == ukw or s == usw or s == key:
            return entry
    return None

def format_entry_text(entry: dict):
    uk = entry["uk"]
    us = entry["us"]
    text = (
        f"🟦 UK: {uk['word']}  [{uk['ipa']}] — {uk['desc']}\n"
        f"🟥 US: {us['word']}  [{us['ipa']}] — {us['desc']}\n"
        f"🔎 Значение: {entry.get('meaning','-')}"
    )
    return text

# /start
@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📘 Глоссарий", callback_data="glossary"),
        InlineKeyboardButton("🎲 Случайное слово", callback_data="random")
    )
    text = (
        "👋 Привет! Я — бот-глоссарий UK/US.\n\n"
        "Отправь слово или используй команды:\n"
        "/translate <слово>\n"
        "/glossary\n"
        "/random\n"
        "/pronounce <слово>\n"
    )
    await message.answer(text, reply_markup=kb)

# /help
@dp.message_handler(commands=['help'])
async def cmd_help(message: types.Message):
    await message.answer("Помощь:\n/translate <слово>\n/glossary\n/random\n/pronounce <слово>")

# /translate
@dp.message_handler(commands=['translate'])
async def cmd_translate(message: types.Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.reply("Напиши слово после команды: /translate truck")
        return
    query = parts[1]
    entry = find_entry(query)
    if entry:
        await message.answer(format_entry_text(entry))
    else:
        await message.answer("Слово не найдено в глоссарии.")

# /glossary
@dp.message_handler(commands=['glossary'])
async def cmd_glossary(message: types.Message):
    lines = []
    for k, e in words.items():
        lines.append(f"{e['uk']['word']} / {e['us']['word']} — {e.get('meaning','-')}")
    text = "📘 Глоссарий:\n\n" + "\n".join(lines)
    await message.answer(text)# /random
@dp.message_handler(commands=['random'])
async def cmd_random(message: types.Message):
    key = random.choice(list(words.keys()))
    entry = words[key]
    await message.answer("🎲 Случайное слово:\n\n" + format_entry_text(entry))

# /pronounce
@dp.message_handler(commands=['pronounce'])
async def cmd_pronounce(message: types.Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.reply("Укажи слово: /pronounce apartment")
        return
    query = parts[1]
    entry = find_entry(query)
    if not entry:
        await message.answer("Слово не найдено.")
        return

    uk_word = entry['uk']['word']
    us_word = entry['us']['word']

    # функция для создания временного mp3 файла
    def make_tts(text, tld):
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tmp.close()
        gTTS(text, lang="en", tld=tld).save(tmp.name)
        return tmp.name

    # UK
    try:
        fn_uk = make_tts(uk_word, "co.uk")
        await message.answer(f"🔊 UK: {uk_word}")
        with open(fn_uk, "rb") as f:
            await message.answer_voice(f)
        os.remove(fn_uk)
    except Exception as e:
        await message.answer("Не удалось сгенерировать UK-озвучку: " + str(e))

    # US
    try:
        fn_us = make_tts(us_word, "com")
        await message.answer(f"🔊 US: {us_word}")
        with open(fn_us, "rb") as f:
            await message.answer_voice(f)
        os.remove(fn_us)
    except Exception as e:
        await message.answer("Не удалось сгенерировать US-озвучку: " + str(e))

# plain text handler — если пользователь просто пишет слово
@dp.message_handler()
async def plain_text(message: types.Message):
    text = message.text.strip()
    if not text:
        return
    entry = find_entry(text)
    if entry:
        await message.answer(format_entry_text(entry))
    else:
        await message.answer("Слово не найдено. Попробуй /translate <слово>.")

# запуск
if __name__ == "__main__":
    print("Запуск бота...")
    executor.start_polling(dp, skip_updates=True)