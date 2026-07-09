from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.main_menu import get_main_menu

router = Router()


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    await message.answer(
        (
            "🎬 <b>Welcome to BingeBot!</b>\n\n"
            "Your personal entertainment assistant.\n\n"
            "I can help you discover:\n"
            "🎥 Movies\n"
            "📺 TV Series\n"
            "🍿 Anime\n"
            "🎞️ Documentaries\n\n"
            "Choose an option below."
        ),
        reply_markup=get_main_menu(),
        parse_mode="HTML",
    )
