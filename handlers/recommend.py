import random

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from keyboards.genres import get_movie_genres
from keyboards.movie_menu import get_movie_browse_menu
from keyboards.preferences import get_preferences_menu
from keyboards.recommend import get_category_menu
from keyboards.recommendation import get_recommendation_menu
from keyboards.runtime import get_runtime_menu
from keyboards.summary import get_summary_menu
from services.tmdb import tmdb
from states.recommendation import RecommendationState
from utils.constants import RUNTIME_LABELS, TMDB_GENRES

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


@router.callback_query(F.data.startswith("runtime:"))
async def select_runtime(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    runtime = callback.data.split(":")[1]

    if runtime == "back":
        data = await state.get_data()
        genre = data.get("genre")

        await callback.message.edit_text(
            "🎯 <b>Choose your preference</b>\n\n"
            "Select the type of movie you're looking for.",
            reply_markup=get_preferences_menu(genre),
            parse_mode="HTML",
        )

        await callback.answer()
        return

    await state.update_data(runtime=runtime)

    data = await state.get_data()

    category = data.get("category", "Unknown").title()
    genre = data.get("genre", "Unknown").replace("_", " ").title()
    preference = data.get("preference", "Unknown").replace("_", " ").title()
    runtime = RUNTIME_LABELS.get(runtime, "Unknown")

    await callback.message.edit_text(
        (
            "📋 <b>Your Recommendation Preferences</b>\n\n"
            f"🎬 Category: <b>{category}</b>\n"
            f"🎭 Genre: <b>{genre}</b>\n"
            f"🎯 Preference: <b>{preference}</b>\n"
            f"⏱ Runtime: <b>{runtime}</b>\n\n"
            "Everything looks good! Ready to find something to watch?"
        ),
        parse_mode="HTML",
        reply_markup=get_summary_menu(),
    )

    await callback.answer()


@router.callback_query(F.data == "recommend:results")
async def recommend_results(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    data = await state.get_data()

    genre = data.get("genre")

    genre_id = TMDB_GENRES.get(genre)

    if genre_id is None:
        await callback.answer(
            "Unknown genre selected.",
            show_alert=True,
        )
        return

    results = await tmdb.discover_movies(genre_id)

    movie = results["results"][0]
    await callback.message.edit_text(
        (
            f"🎬 <b>{movie['title']}</b>\n\n"
            f"⭐ Rating: {movie['vote_average']}\n"
            f"📅 Released: {movie['release_date']}\n\n"
            f"{movie['overview']}"
        ),
        parse_mode="HTML",
        reply_markup=get_recommendation_menu(),
    )

    await callback.answer()


@router.callback_query(F.data == "recommend:another")
async def another_recommendation(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    data = await state.get_data()

    genre = data.get("genre")
    genre_id = TMDB_GENRES.get(genre)

    results = await tmdb.discover_movies(genre_id)

    movie = random.choice(results["results"])

    await callback.message.edit_text(
        (
            f"🎬 <b>{movie['title']}</b>\n\n"
            f"⭐ Rating: {movie['vote_average']}/10\n"
            f"📅 Released: {movie['release_date']}\n\n"
            f"{movie['overview']}"
        ),
        parse_mode="HTML",
        reply_markup=get_recommendation_menu(),
    )

    await callback.answer()


@router.callback_query(F.data == "summary:back")
async def back_to_summary(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    data = await state.get_data()

    category = data.get("category", "Unknown").title()
    genre = data.get("genre", "Unknown").replace("_", " ").title()
    preference = data.get("preference", "Unknown").replace("_", " ").title()

    runtime = RUNTIME_LABELS.get(
        data.get("runtime"),
        "Unknown",
    )

    await callback.message.edit_text(
        (
            "📋 <b>Your Recommendation Preferences</b>\n\n"
            f"🎬 Category: <b>{category}</b>\n"
            f"🎭 Genre: <b>{genre}</b>\n"
            f"🎯 Preference: <b>{preference}</b>\n"
            f"⏱ Runtime: <b>{runtime}</b>\n\n"
            "Everything looks good! Ready to find something to watch?"
        ),
        parse_mode="HTML",
        reply_markup=get_summary_menu(),
    )

    await callback.answer()
