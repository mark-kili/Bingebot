from .navigation import router as navigation_router
from .recommend import router as recommend_router
from .start import router as start_router

routers = [
    start_router,
    navigation_router,
    recommend_router,
]
