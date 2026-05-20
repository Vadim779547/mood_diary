from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
start_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Записать настроение", callback_data="write_mood")]
])
moods_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="отличное", callback_data="mood:best")],
    [InlineKeyboardButton(text="хорошее", callback_data="mood:good")],
    [InlineKeyboardButton(text="нормальное", callback_data="mood:normal")],
    [InlineKeyboardButton(text="плохое", callback_data="mood:bad")],
    [InlineKeyboardButton(text="ужасное", callback_data="mood:worst")]
])
comment_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Да", callback_data="comm:yes")],
    [InlineKeyboardButton(text="Нет", callback_data="comm:no")]
])
confirm_delete_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="да", callback_data="delete:yes")],
    [InlineKeyboardButton(text="нет", callback_data="delete:no")]
])