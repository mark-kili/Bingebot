from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_summary_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔍 Find Recommendations",
                    callback_data="recommend:results",
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="runtime:back",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )
