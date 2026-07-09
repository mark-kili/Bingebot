from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎥 Recommend",
                    callback_data="recommend",
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔥 Trending",
                    callback_data="trending",
                ),
                InlineKeyboardButton(
                    text="⭐ Top Rated",
                    callback_data="top_rated",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📜 Watchlist",
                    callback_data="watchlist",
                ),
                InlineKeyboardButton(
                    text="👤 Profile",
                    callback_data="profile",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⚙️ Settings",
                    callback_data="settings",
                )
            ],
        ]
    )