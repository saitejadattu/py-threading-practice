import threading
import time
count  = 0

lock = threading.Lock()
start = time.time()

def increament():
    global count
    for _ in range(100000):
        count += 1

threds = [threading.Thread(target=increament) for _ in range(10)]
[i.start() for i in threds]
[i.join() for i in threds]

end = time.time()

print(f"count {count}, ended in {end - start:.2} secnods")