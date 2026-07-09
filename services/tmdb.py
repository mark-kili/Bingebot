import aiohttp

from config import config


class TMDBService:
    BASE_URL = "https://api.themoviedb.org/3"

    def __init__(self) -> None:
        self.api_key = config.tmdb_api_key

    async def discover_movies(self, genre_id: int) -> dict:
        url = f"{self.BASE_URL}/discover/movie"

        params = {
            "api_key": self.api_key,
            "with_genres": genre_id,
            "sort_by": "vote_average.desc",
            "vote_count.gte": 500,
        }

        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()


tmdb = TMDBService()
