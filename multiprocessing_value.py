from multiprocessing import Process, Value

def create(counter):
    for _ in range(10000):
        with counter.get_lock():
            counter.value += 1

counter = Value("i", 0)
processes = [Process(target=create, args=(counter,)) for _ in range(4)]

[p.start() for p in processes]
[p.join() for p in processes]

print("this is the end", counter.value)