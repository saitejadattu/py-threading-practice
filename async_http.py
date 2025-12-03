import asyncio
import aiohttp


async def request_call(session, url):
    async with session.get(url) as response:
        print(f"{url}")

async def main():
    urls = ["http://httpbin.org/delay/2"] * 3
    async with aiohttp.ClientSession() as session:
        responses = [request_call(session, url) for url in urls]
        await asyncio.gather(*responses)

asyncio.run(main())