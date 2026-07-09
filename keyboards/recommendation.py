from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_recommendation_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔄 Another",
                    callback_data="recommend:another",
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="summary:back",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )
