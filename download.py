import threading
import requests
import time
def download(path):
    print(f"dowunloading started {path}")
    res = requests.get(path)


urls =[
    "https://httpbin.org/imgage/png",
    "https://httpbin.org/imgage/jpeg",
    "https://httpbin.org/imgage/svg"
]

threads = []
start = time.time()

for url in urls:
    thread = threading.Thread(target=download, args=(url, ))
    thread.start()

for thred in threads:
    thred.join()

end = time.time()

print(f"finished downloading in {end - start:.2} seconds")