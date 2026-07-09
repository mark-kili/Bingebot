from aiogram import F, Router
from aiogram.types import CallbackQuery

from keyboards.recommend import get_category_menu

router = Router()


@router.callback_query(F.data == "discover")
async def discover(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        "🎬 What would you like to discover?",
        reply_markup=get_category_menu(),
    )

    await callback.answer()