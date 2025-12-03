from multiprocessing import Process
import time


def cpu_heavy():
    count = 0
    for _ in range(10**9):
        count += 1

start = time.time()

if __name__ == "__main__":
    processes = [Process(target=cpu_heavy) for _ in range(2)]

    [t.start() for t in processes]
    [t.join() for t in processes]


    print(f"ended in {time.time() - start:.2} seconds")