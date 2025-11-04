from aiogram.fsm.state import State, StatesGroup


class Admin_state(StatesGroup):
    start = State()
    finish = State()


class Register(StatesGroup):
    ism = State()
    sinf = State()
    finish = State()


class Test(StatesGroup):
    start = State()
    yena = State()
    finish = State()


class Add_Test(StatesGroup):
    start = State()
    yena = State()
    finish = State()

