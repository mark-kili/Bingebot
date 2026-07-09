from aiogram.fsm.state import State, StatesGroup


class RecommendationState(StatesGroup):
    category = State()
    genre = State()
    preference = State()
    runtime = State()
