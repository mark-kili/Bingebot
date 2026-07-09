from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_movie_genres() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔥 Action",
                    callback_data="genre:action",
                ),
                InlineKeyboardButton(
                    text="😨 Horror",
                    callback_data="genre:horror",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🧠 Thriller",
                    callback_data="genre:thriller",
                ),
                InlineKeyboardButton(
                    text="🕵 Mystery",
                    callback_data="genre:mystery",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="😂 Comedy",
                    callback_data="genre:comedy",
                ),
                InlineKeyboardButton(
                    text="🚀 Sci-Fi",
                    callback_data="genre:scifi",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📚 More Genres",
                    callback_data="genres:more",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="discover",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )
