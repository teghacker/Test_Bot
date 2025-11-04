import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import callback_query, Message, FSInputFile
from confik import *
from buttons import *
from states import *
from base import *
from admin import *
from reg import *
from bot_instance import bot
router = Router()
# bot = Bot(token=token)
logging.basicConfig(level=logging.INFO)
dp = Dispatcher()
dp.include_router(router)
dp.include_router(router_admin)
dp.include_router(router_reg)


# @router.message(CommandStart())
# async def star(message: Message, state: FSMContext):
#     admin_add2()
#     for i in Read_Users():
#         if message.from_user.id == i[1]:
#             await message.answer(f'''👋 Salom <a href="tg://user?id={message.from_user.id}">{message.from_user.first_name}</a>
# ID : <code>{message.from_user.id}</code>
# Username : <code>{message.from_user.username}</code>
# Fullname : <code>{message.from_user.full_name}</code>''',parse_mode="HTML",disable_web_page_preview=True, reply_markup=sahifa)
#             await message.delete()
#             break
#     else:
#         ADD_Users(message.from_user.id,message.from_user.username)
#         await message.answer(f'''👋 Salom <a href="tg://user?id={message.from_user.id}">{message.from_user.first_name}</a>
# ID : <code>{message.from_user.id}</code>
# Username : <code>{message.from_user.username}</code>
# Fullname : <code>{message.from_user.full_name}</code>''',parse_mode="HTML",disable_web_page_preview=True, reply_markup=sahifa)
#         await message.delete()



@router.message(Command('start'))
async def star(message: Message, state:FSMContext):
    admin_add2()
    for i in R_User():
        if message.from_user.id == i[1]:
            await message.answer(f'👋 Salom <a href="tg://user?id={message.from_user.id}">{message.from_user.first_name}</a>\n\n<b>Javobni tekshirish</b> uchun pastdagi tugmani bosing',parse_mode="HTML",disable_web_page_preview=True,reply_markup=sahifa)
            break
    else:
        await message.answer('''✍️ <b>Ism-familiyangizni</b> kiriting.

❗️ Faqat harfdan iborat bo'lishi shart.''', parse_mode="HTML",)
        await state.set_state(Register.ism)
        await message.delete()



@router.callback_query(F.data == 'Quiz')
async def star(call: callback_query, state:FSMContext):
    text = call.data
    await call.message.answer(f'''<b>✍️ Test kodini yuboring.</b>''', parse_mode="HTML", reply_markup=ortga)
    await call.message.delete()
    await state.set_state(Test.start)



@router.message(F.text, Test.start)
async def S(m: Message, state: FSMContext):
    text = m.text
    q=0
    if text == '♻️ Ortga':
        await m.answer(f'👋 Salom <a href="tg://user?id={m.from_user.id}">{m.from_user.first_name}</a>\nTest tekshirish uchun pastdagi tugmani bosing',parse_mode="HTML",disable_web_page_preview=True,reply_markup=sahifa)
        await state.clear()
        await m.delete()
    else:
        if text.isdigit():
            for i in R_Qod():
                if i[1] == int(text):
                    await m.answer('1 - test javobini yuboring')
                    await state.update_data({'qod':text})
                    await state.update_data({'son':1})
                    await state.update_data({'natija':0})
                    await state.set_state(Test.yena)
                    await m.delete()
                    for j in R_Test():
                        if j[1] == int(text):
                            q+=1
                    await state.update_data({'cnt':q})
                    print(q)
                    # print('ha')
                    break
            else:
                await m.answer('🔄 <b>Test kodi mavjud emas, iltimos, qayta urinib ko\'ring.</b> ', parse_mode="HTML")
                await state.set_state(Test.start)
                await m.delete()
        else:
            await m.answer('🔄 <b>Test kodi mavjud emas, iltimos, qayta urinib ko\'ring.</b> ', parse_mode="HTML")
            await state.set_state(Test.start)
            await m.delete()



@router.message(F.text, Test.yena)
async def S(m: Message, state: FSMContext):
    text = m.text
    data = await state.get_data()
    mk=0
    for i in R_Test():
        if i[1] == int(data.get('qod')):
            mk+=1
    for i in R_User():
        if i[1] == m.from_user.id:
            a,b=i[3],i[4]
    if data.get('cnt') == data.get('son'):
        for i in R_Test():
            if i[1] == int(data.get('qod')):
                if i[2] == int(data.get('son')):
                    if (f'{i[3]}'.lower()) == (f'{text}'.lower()):
                        await m.answer(f'🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')+1}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija')+1)} ')
                        await bot.send_message(chat_id='-1003131993202', text=f'🧑‍💻 Username : {m.from_user.username}\n\n🧑‍💻 Foydalanuvchi : {a}\n\n🧑‍💻 Sinf : {b}\n\n🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')+1}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija')+1)} ')
                        await state.clear()
                    else:
                        await m.answer(f'🎯 Test Kodi : {data.get('qod')} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija'))} ')
                        await bot.send_message(chat_id='-1003131993202', text=f'🧑‍💻 Username : {m.from_user.username}\n\n🧑‍💻 Foydalanuvchi : {a}\n\n🧑‍💻 Sinf : {b}\n\n🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija'))} ')
                        await state.clear()
        await state.clear()
        await m.delete()
    else:
        for i in R_Test():
            if i[1] == int(data.get('qod')):
                if i[2] == int(data.get('son')):
                    if (f'{i[3]}'.lower()) == (f'{text}'.lower()):
                        data['natija'] = int(data['natija']) + 1
                        await state.update_data(data)
                        data['son'] = int(data['son']) + 1
                        await state.update_data(data)
                        print(data.get('natija'))
                        await m.answer(f'{data.get('son')} - test javobini yuboring')
                        await state.set_state(Test.finish)
                        # await m.delete()
                        break
                    else:
                        data['son'] = int(data['son']) + 1
                        await state.update_data(data)
                        print(data.get('natija'))
                        await m.answer(f'{data.get('son')} - test javobini yuboring')
                        await state.set_state(Test.finish)
                        # await m.delete()
                        break
    



@router.message(F.text, Test.finish)
async def S(m: Message, state: FSMContext):
    text = m.text
    data = await state.get_data()
    mk=0
    for i in R_Test():
        if i[1] == int(data.get('qod')):
            mk+=1
    for i in R_User():
        if i[1] == m.from_user.id:
            a,b=i[3],i[4]
    if data.get('cnt') == data.get('son'):
        for i in R_Test():
            if i[1] == int(data.get('qod')):
                if i[2] == int(data.get('son')):
                    if (f'{i[3]}'.lower()) == (f'{text}'.lower()):
                        await m.answer(f'🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')+1}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija')+1)} ')
                        await bot.send_message(chat_id='-1003131993202', text=f'🧑‍💻 Username : {m.from_user.username}\n\n🧑‍💻 Foydalanuvchi : {a}\n\n🧑‍💻 Sinf : {b}\n🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')+1}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija')+1)} ')
                        await state.clear()
                    else:
                        await bot.send_message(chat_id='-1003131993202', text=f'🧑‍💻 Username : {m.from_user.username}\n\n🧑‍💻 Foydalanuvchi : {a}\n\n🧑‍💻 Sinf : {b}\n🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija'))} ')
                        await m.answer(f'🎯 Test Kodi : {data.get("qod")} \n\n🔢 Jami testlar soni : {mk}\n\n✅ To\'g\'ri javoblar soni : {data.get('natija')}\n\n❌ Noto\'g\'ri javoblar soni : {mk-(data.get('natija'))} ')
                        await state.clear()
        await state.clear()
        await m.delete()
    else:
        for i in R_Test():
            if i[1] == int(data.get('qod')):
                if i[2] == int(data.get('son')):
                    if (f'{i[3]}'.lower()) == (f'{text}'.lower()):
                        data['natija'] = int(data['natija']) + 1
                        await state.update_data(data)
                        data['son'] = int(data['son']) + 1
                        await state.update_data(data)
                        print(data.get('natija'))
                        await m.answer(f'{data.get('son')} - test javobini yuboring')
                        await state.set_state(Test.yena)
                        # await m.delete()
                        break
                    else:
                        data['son'] = int(data['son']) + 1
                        await state.update_data(data)
                        print(data.get('natija'))
                        await m.answer(f'{data.get('son')} - test javobini yuboring')
                        await state.set_state(Test.yena)
                        # await m.delete()
                        break
















async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())