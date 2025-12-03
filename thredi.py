import threading
import time

def fame():
    print("thread has started")
    count = 0
    for _ in range(100_000_000):
        count += 1

    print("thread has ended")

if __name__ == "__main__":
    start = time.time()
    fame1 = threading.Thread(target=fame)
    fame2 = threading.Thread(target=fame)
    fame1.start()
    fame2.start()
    fame1.join()
    fame2.join()
    end = time.time()
print(f"thread excecution time {end - start:.2} seconds")