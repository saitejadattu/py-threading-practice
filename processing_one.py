import threading
import time

def timer():
    count = 0
    for _ in range(10**9):
        count+= 1 
    
start = time.time()
threads = [threading.Thread(target=timer) for _ in range(2)]

[t.start() for t in threads]
[t.join() for t in threads]

print(f"ended in {time.time() - start:.2} seconds")