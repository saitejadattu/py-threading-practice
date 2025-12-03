from concurrent.futures import ProcessPoolExecutor
import asyncio


def crypt(passw):
    print("started")
    return f"{passw[::-1]}"


async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as process:
        result = await loop.run_in_executor(process, crypt, "saiteja123")
        print(result)

asyncio.run(main())