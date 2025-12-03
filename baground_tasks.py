import asyncio
import time
import threading
def bg_task():
    while True:
        print("task is executed")
        time.sleep(2)

async def order():
    await asyncio.sleep(2)
    print("order done")


threading.Thread(target=bg_task, daemon=True).start()

asyncio.run(order())