from multiprocessing import Process, Queue


def create(queue):
    queue.put("ooora")

queue = Queue()

process= Process(target=create, args=(queue,))


process.start()
process.join()

print(queue.get())

