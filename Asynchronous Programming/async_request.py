# import aiohttp
# import asyncio

# async def fetch_page(url):
#     async with aiohttp.ClientSession() as session:
#         async with session.get(url) as response:
#             print(response.status)
#             return response.status

# # async def main():
# #     await fetch_page("https://google.com")
# tasks = [fetch_page("https://google.com") for _ in range(10)]
# asyncio.runs(asyncio.gather(*tasks))

import aiohttp
import asyncio

async def fetch_page(session, url):
    async with asyncio.timeout(10):
        async with session.get(url) as response:
            print(response.status)
            return response.status

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [
            fetch_page(session, "https://google.com")
            for _ in range(10)
        ]
        await asyncio.gather(*tasks)

asyncio.run(main())

