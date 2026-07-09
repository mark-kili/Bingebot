from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_category_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎬 Movie",
                    callback_data="recommend:movie",
                ),
                InlineKeyboardButton(
                    text="📺 TV Series",
                    callback_data="recommend:series",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🍿 Anime",
                    callback_data="recommend:anime",
                ),
                InlineKeyboardButton(
                    text="🎞 Documentary",
                    callback_data="recommend:documentary",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🏠 Main Menu",
                    callback_data="menu:home",
                )
            ],
        ]
    )
