import asyncio

from services.tmdb import tmdb


async def main():
    data = await tmdb.discover_movies(27)  # 27 = Horror
    print(data)


if __name__ == "__main__":
    asyncio.run(main())
