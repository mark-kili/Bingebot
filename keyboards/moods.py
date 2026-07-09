from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_mood_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="😂 Funny",
                    callback_data="mood:funny",
                ),
                InlineKeyboardButton(
                    text="😨 Scary",
                    callback_data="mood:scary",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🤯 Mind-blowing",
                    callback_data="mood:mind_bending",
                ),
                InlineKeyboardButton(
                    text="🥹 Emotional",
                    callback_data="mood:emotional",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="😌 Relaxing",
                    callback_data="mood:relaxing",
                ),
                InlineKeyboardButton(
                    text="🔥 Intense",
                    callback_data="mood:intense",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data="browse:genres",
                ),
                InlineKeyboardButton(
                    text="🏠 Home",
                    callback_data="menu:home",
                ),
            ],
        ]
    )