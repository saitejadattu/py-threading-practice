import threading
import time


def order():
    for i in range(1,5):
        print(f"order is taking for person {i}")
        time.sleep(1)
def meal():
    for i in range(1,5):
        print(f"order is processing for person {i}")
        time.sleep(1)

order_thread = threading.Thread(target=order)
meal_thread = threading.Thread(target=meal)


order_thread.start()
meal_thread.start()


order_thread.join()
order_thread.join()
print("meals prepared")