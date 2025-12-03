from multiprocessing import Process
import time

def fame():
    print(f"process has been started")
    count = 0
    for _ in range(100_000_000):
        count += 1 
    print(f"end of the process")

if __name__  == "__main__":
    start = time.time()
    process1 = Process(target=fame)
    Process2 = Process(target=fame)
    process1.start()
    Process2.start()
    process1.join()
    Process2.join()
    end = time.time()

print(f"process time {end - start:.2} seconds")
