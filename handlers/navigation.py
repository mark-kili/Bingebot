from aiogram import F, Router
from aiogram.types import CallbackQuery

from keyboards.main_menu import get_main_menu

router = Router()


@router.callback_query(F.data == "menu:home")
async def home(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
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

    await callback.answer()
