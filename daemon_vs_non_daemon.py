import threading
import asyncio
import time

def bg():
    while True:
        print("bg is executed")
        time.sleep(3)

threading.Thread(target=bg, daemon=True).start()

