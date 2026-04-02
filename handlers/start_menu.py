from aiogram.filters.command import CommandStart
from aiogram import Router
from aiogram import types

router = Router()


@router.message(CommandStart())
async def start_menu(message: types.Message):
    await message.answer("В розробці...")