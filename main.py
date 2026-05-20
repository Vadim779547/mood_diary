from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from config import TOKEN
from database import init_db, save_mood, get_history, format_history, get_quote, get_last_mood, format_last_mood, delete_last_mood, update_last_comment, get_posts_demo
from models import MoodEntry, BaseEntry
from buttons import start_keyboard, moods_keyboard, comment_keyboard, confirm_delete_keyboard
import re
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()
temp_moods = {}
waiting_comment = set()
editing_data = {}
editing_comment = set()
confirm_delete = set()
waiting_word = set()
def reset_user(user_id):
    waiting_comment.discard(user_id)
    temp_moods.pop(user_id, None)
def save_rec(user_id, comment):
    mood = temp_moods[user_id]["mood"]
    entry = MoodEntry(user_id, mood, comment)
    print(entry.get_info())
    save_mood(entry.user_id, entry.mood, entry.comment, entry.created_at)
    quote = get_quote()
    return quote
@dp.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id
    reset_user(user_id)
    await message.answer(
        "Привет, это бот-дневник настроения.\nНажми кнопку, чтобы записать настроение.",
        reply_markup=start_keyboard)
@dp.callback_query(F.data == "write_mood")
async def write_mood(cq: CallbackQuery):
    user_id = cq.from_user.id
    reset_user(user_id)
    await cq.message.edit_text("Какое у тебя настроение?",reply_markup=moods_keyboard)
@dp.callback_query(F.data.startswith("mood:"))
async def mood(cq: CallbackQuery):
    user_id = cq.from_user.id
    data = cq.data.split(":")
    action,mood = data
    temp_moods[user_id] = {"user_id":user_id, "mood":mood}
    await cq.message.answer("Добавить коментарий?", reply_markup=comment_keyboard)
@dp.callback_query(F.data.startswith("comm:"))
async def comm(cq: CallbackQuery):
    user_id = cq.from_user.id
    action,answer = cq.data.split(":")
    if answer == "yes":
        waiting_comment.add(user_id)
        await cq.message.answer("напишите комментарий")
    elif answer == "no":
        comment = None
        quote = save_rec(user_id, comment)
        reset_user(user_id)
        await cq.message.answer(f"Настроение сохранено\n Цитата дня: \n{quote}")
@dp.message(Command("history"))
async def history(message: Message):
    user_id = message.from_user.id
    reset_user(user_id)
    hist = get_history(user_id)
    if not hist:
        await message.answer("нет записей")
    else:
        form = format_history(hist)
        text = "\n".join(form)
        await message.answer(text)
@dp.message(Command("search"))
async def search(message: Message):
    user_id = message.from_user.id
    await message.answer("Напишите слово по которому искать")
    waiting_word.add(user_id)
@dp.message(Command("last"))
async def last(message: Message):
    user_id = message.from_user.id
    last_mood = get_last_mood(user_id)
    if not last_mood:
        await message.answer("у тебя нет записей")
    else:
        form_last = format_last_mood(last_mood)
        await message.answer(form_last)
@dp.message(Command("delete_last"))
async def delete_last(message: Message):
    user_id = message.from_user.id
    last_mood = get_last_mood(user_id)
    if not last_mood:
        await message.answer("нет последней записи")
    else:
        confirm_delete.add(user_id)
        await message.answer("вы точно хотите удалить?", reply_markup=confirm_delete_keyboard)
@dp.callback_query(F.data.startswith("delete:"))
async def delete(cq: CallbackQuery):
    user_id = cq.from_user.id
    last_mood = get_last_mood(user_id)
    action,answer = cq.data.split(":")
    if user_id in confirm_delete:
        if answer == "yes":
            created_at = last_mood["created_at"]
            delete_last_mood(user_id, created_at)
            await cq.message.answer("удаленно")
        elif answer == "no":
            await cq.message.answer("действие отменено")
        confirm_delete.discard(user_id)
@dp.message(Command("edit_last"))
async def edit_last(message: Message):
    user_id = message.from_user.id
    last_mood = get_last_mood(user_id)
    if not last_mood:
        await message.answer("нет последней записи")
    else:
        created_at = last_mood["created_at"]
        editing_comment.add(user_id)
        editing_data[user_id] = created_at
        await message.answer("введите новый комментарий")
@dp.message(Command("api_demo"))
async def api_demo(message: Message):
    posts = get_posts_demo()
    await message.answer(posts)
@dp.message()
async def comment(message: Message):
    user_id = message.from_user.id
    if user_id in editing_comment:
        new_comment = message.text
        created_at = editing_data[user_id]
        update_last_comment(new_comment, user_id, created_at)
        editing_comment.discard(user_id)
        editing_data.pop(user_id)
        await message.answer("комментанрий обновлен")
        return
    elif user_id in waiting_comment:
        comment = message.text
        quote = save_rec(user_id, comment)
        reset_user(user_id)
        await message.answer(f"Настроение и комментарий сохранены\n Цитата дня: \n{quote}")
    elif user_id in waiting_word:
        word = message.text
        history = get_history(user_id)
        result = []
        for i in history:
            if i["comment"] is not None and re.search(word, i["comment"], re.IGNORECASE):
                result.append(i["comment"])
        if not result:
            await message.answer("Ничего не найдено")
        else:
            await message.answer("\n".join(result))
    waiting_word.discard(user_id)
async def main():
    init_db()
    await dp.start_polling(bot)
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
