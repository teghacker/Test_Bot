import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router, html, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import callback_query, Message, FSInputFile
from confik import *
from buttons import *
from states import *
from base import *
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
router_reg = Router()

@router_reg.message(F.text, Register.ism)
async def S(m: Message, state: FSMContext):
    text = m.text
    if text.isdigit():
        await m.answer('''❌ Kechirasiz, faqat harflardan foydalaning. Tekshirib qayta yuboring.''')
        await state.set_state(Register.ism)
        await m.delete()
    else:
        sinf = InlineKeyboardBuilder()
        for i in sinf1:
            sinf.button(text=f"🎓 {i} - sinf",callback_data=f"{i}")
        sinf.adjust(2)
        await state.update_data({'ism':text})
        await m.answer('''🔹Sinfingizni tanlang. ''', reply_markup=sinf.as_markup())
        await state.set_state(Register.finish)
        # await m.delete()


# @router.callback_query(F.data, Register.sinf)
# async def star(call: callback_query, state:FSMContext):
#     text = call.data
#     await state.update_data({'sinf':text})
#     data = await state.get_data()
#     await call.message.answer(f'''
# 🙎🏻‍♂️ Foydalanuvchi: {data.get('ism')}
# 🏫 Sinf: {text}

# ☝️ Ma'lumotlaringiz to‘g‘rimi?''', reply_markup=hy)
#     await state.set_state(Register.finish)
#     await call.message.delete()



@router_reg.callback_query(F.data, Register.finish)
async def star(call: callback_query, state:FSMContext):
    text = call.data
    data = await state.get_data()
#     if text == 'Rad':
#         await state.clear()
#         await call.message.answer('Keling Boshdan boshlaymiz')
#         await call.message.answer('''✍️ Ism-familiyangizni kiriting.

# ❗️ Faqat harfdan iborat bo'lishi shart.''')
#         await state.set_state(Register.ism)
#         await call.message.delete()
#     else:
    ADD_User(call.from_user.id, call.from_user.username, data.get('ism'), text)
    await call.message.answer(
    f'👋 Salom <a href="tg://user?id={call.from_user.id}">{call.from_user.first_name}</a>\n'
    'Test tekshirish uchun pastdagi tugmani bosing',
    parse_mode="HTML",
    disable_web_page_preview=True,
    reply_markup=sahifa
)        
    await call.message.delete()
    await state.clear()
