import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router, html, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import callback_query, Message, FSInputFile, InputFile
from confik import *
from buttons import *
from states import *
from base import *
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from bot_instance import bot
import pandas as pd
router_admin = Router()


@router_admin.message(Command('admin'),F.from_user.id.in_(admin))
async def star(message: Message, state:FSMContext):
    admin_add1()
    await message.answer('👤 Admin nima qilmoqchisiz ? ', reply_markup=admin_buttons)
    # await message.delete()



@router_admin.callback_query(F.data == 'sub')
async def star(call: callback_query, state:FSMContext):
    data = {"№": [], "User_Id": [], "Username": [], "Sinf": []}
    cnt=0
    for i in Read_Users():
        data["№"].append(i[0])
        data["User_Id"].append(i[1])
        data["Username"].append(i[2])
        data["Sinf"].append(i[4])
        cnt+=1
    df = pd.DataFrame(data)
    df.to_excel("Subscribers.xlsx", index=False)
    file_path = FSInputFile("Subscribers.xlsx")
    await call.message.answer_document(document=file_path, caption=f'Count : {cnt}')
    await call.message.delete()


@router_admin.callback_query(F.data == 'admin')
async def star(call: callback_query, state:FSMContext):
    admins = InlineKeyboardBuilder()
    for i in admin:
        admins.button(text=f"{(await call.bot.get_chat(i)).username or "NoUsername"}", url=f"tg://user?id={i}")
    admins.button(text=f'➕ ADD admin', callback_data=f"ADD_admin")
    admins.button(text=f'➖ Remove admin', callback_data=f"Remove_admin")
    admins.adjust(1)
    await call.message.answer('👤 Adminlar ', reply_markup=admins.as_markup())
    await state.set_state(Admin_state.start)
    await call.message.delete()



@router_admin.callback_query(F.data, Admin_state.start)
async def star(call: callback_query, state:FSMContext):
    text = call.data
    if text == 'ADD_admin':
        await call.message.answer('Id kiriting : ')
        await state.update_data({'manba':'add'})
        await state.set_state(Admin_state.finish)
        await call.message.delete()
    else:
        await call.message.answer('Id kiriting : ')
        await state.update_data({'manba':'remove'})
        await state.set_state(Admin_state.finish)
        await call.message.delete()


@router_admin.message(F.text, Admin_state.finish)
async def S(message: Message, state: FSMContext):
    text = message.text
    data = await state.get_data()
    if data.get('manba') == 'add':
        ADD_Admins(int(text))
        await message.answer_sticker(sticker='CAACAgEAAxkBAAENST9nU6nRQSsmjCO4viJLrCIquE-DpwACnwMAAonfWETOikC8ytx7RTYE')
        await state.clear()
        await message.delete()
        admin_add2()
    else:
        Delete_Admins(int(text))
        await message.answer_sticker(sticker='CAACAgEAAxkBAAENST9nU6nRQSsmjCO4viJLrCIquE-DpwACnwMAAonfWETOikC8ytx7RTYE')
        await state.clear()
        await message.delete()
        admin_add2()


'---------------------------------------------------------------------------------------------------------------------------------------------'


# @router_admin.message(Command('admin'),F.from_user.id.in_(admin))
# async def star(message: Message, state:FSMContext):
#     await message.answer('👤 Admin nima qilmoqchisiz ? ', reply_markup=adminn)
#     await message.delete()



@router_admin.callback_query(F.data == 'Test')
async def star(call: callback_query, state:FSMContext):
    await call.message.answer("Test kodini yuboring. ", reply_markup=ortga)
    await state.set_state(Add_Test.start)
    await call.message.delete()


@router_admin.message(F.text, Add_Test.start)
async def star(message: Message, state:FSMContext):
    text = message.text
    if text == '♻️ Ortga':
        await message.answer('👤 Admin nima qilmoqchisiz ? ', reply_markup=admin_buttons)
        await state.clear()
        await message.delete()
    else:
        for i in R_Qod():
            if i[1] == int(text):
                await message.answer('Bunday Kodli test mavjud\nBoshqa kod yuboring')
                await state.set_state(Add_Test.start)
                await message.delete()
                break
        else:
            ADD_Qod(text)
            await message.answer('1 - test javobini yuboring')
            await state.update_data({'qod':text})
            await state.update_data({'son':1})
            await state.set_state(Add_Test.yena)
            await message.delete()



@router_admin.message(F.text, Add_Test.yena)
async def star(message: Message, state:FSMContext):
    text = message.text
    if text == '🛑 Testni yakunlash':
        await message.answer('👤 Admin nima qilmoqchisiz ? ', reply_markup=admin_buttons)
        await state.clear()
        await message.delete()
    else:
        data = await state.get_data()
        ADD_Test(data.get('qod'),data.get('son'), text)
        data['son'] = int(data['son']) + 1
        await state.update_data(data)
        await message.answer(f'{data.get('son')} - test javobini yuboring', reply_markup=yakun)
        await state.set_state(Add_Test.finish)
        await message.delete()



@router_admin.message(F.text, Add_Test.finish)
async def star(message: Message, state:FSMContext):
    text = message.text
    if text == '🛑 Testni yakunlash':
        await message.answer('👤 Admin nima qilmoqchisiz ? ', reply_markup=admin_buttons)
        await state.clear()
        await message.delete()
    else:
        data = await state.get_data()
        ADD_Test(data.get('qod'),data.get('son'), text)
        data['son'] = int(data['son']) + 1
        await state.update_data(data)
        await message.answer(f'{data.get('son')} - test javobini yuboring', reply_markup=yakun)
        await state.set_state(Add_Test.yena)
        await message.delete()

