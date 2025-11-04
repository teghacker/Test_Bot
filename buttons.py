from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup , KeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder
from confik import *
from bot_instance import bot

admin_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="📝 Test qoshish", callback_data="Test")],
        [InlineKeyboardButton(text="Subscribers", callback_data="sub")],
        [InlineKeyboardButton(text="Admins", callback_data="admin")],
    ]
)












sahifa = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✅ Javobni tekshirish", callback_data="Quiz")],
    ]
)


ortga = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="♻️ Ortga")],
    ],resize_keyboard=True
)

yakun = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="🛑 Testni yakunlash")],
    ],resize_keyboard=True
)


buttt = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="♻️ Ortga", callback_data="Ortga")],
    ]
)


hy = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Ha, Qabul qilish ✅", callback_data="Qabul"),InlineKeyboardButton(text="Yo'q, Rad etish ❌", callback_data="Rad")],
    ]
)


# adminn = InlineKeyboardMarkup(
#     inline_keyboard=[
#         [InlineKeyboardButton(text="📝 Test qoshish", callback_data="Test")],
#     ]
# )
