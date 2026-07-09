from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from keyboards.genres import get_movie_genres
from keyboards.movie_menu import get_movie_browse_menu
from keyboards.preferences import get_preferences_menu
from keyboards.recommend import get_category_menu
from keyboards.runtime import get_runtime_menu
from states.recommendation import RecommendationState

router = Router()


@router.callback_query(F.data == "discover")
async def discover(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        "🎬 What would you like to discover?",
        reply_markup=get_category_menu(),
    )

    await callback.answer()


@router.callback_query(F.data == "recommend:movie")
async def movie_menu(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    await state.set_state(RecommendationState.category)
    await state.update_data(category="movie")
    await callback.message.edit_text(
        ("🎬 <b>Movies</b>\n\nHow would you like to discover movies?"),
        reply_markup=get_movie_browse_menu(),
        parse_mode="HTML",
    )

    await callback.answer()


@router.callback_query(F.data == "browse:genres")
async def browse_genres(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        ("🎭 <b>Movie Genres</b>\n\nChoose a genre."),
        reply_markup=get_movie_genres(),
        parse_mode="HTML",
    )

    await callback.answer()


@router.callback_query(F.data.startswith("genre:"))
async def select_genre(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    genre = callback.data.split(":")[1]

    await state.update_data(genre=genre)
    await state.set_state(RecommendationState.preference)

    await callback.message.edit_text(
        ("😊 <b>Choose your preference</b>\n\nHow do you want this movie to feel?"),
        reply_markup=get_preferences_menu(genre),
        parse_mode="HTML",
    )

    await callback.answer()


@router.callback_query(F.data.startswith("preference:"))
async def select_preference(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    preference = callback.data.split(":")[1]

    await state.update_data(preference=preference)
    await state.set_state(RecommendationState.runtime)

    await callback.message.edit_text(
        (
            "⏱ <b>How much time do you have today?</b>\n\n"
            "Let's narrow it down a little more."
        ),
        reply_markup=get_runtime_menu(),
        parse_mode="HTML",
    )

    await callback.answer()
