import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def sync_fun(item):
    print(f"started sync {item}")
    time.sleep(3)
    return f"executed {item}"


async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, sync_fun, "this is me")
        print(result)


asyncio.run(main())