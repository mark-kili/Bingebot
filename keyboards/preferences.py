from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from utils.constants import GENRE_PREFERENCES


def get_preferences_menu(genre: str) -> InlineKeyboardMarkup:
    keyboard = []

    preferences = GENRE_PREFERENCES.get(genre, [])

    # Create rows with 2 buttons each
    for i in range(0, len(preferences), 2):
        row = []

        for text, value in preferences[i : i + 2]:
            row.append(
                InlineKeyboardButton(
                    text=text,
                    callback_data=f"preference:{value}",
                )
            )

        keyboard.append(row)

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅ Back",
                callback_data="browse:genres",
            ),
            InlineKeyboardButton(
                text="🏠 Home",
                callback_data="menu:home",
            ),
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
