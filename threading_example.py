# -----------------------------------------
# أحمد محمود عثمان محمد – 23012707
# Threading Example
# -----------------------------------------

import threading
import time

def worker(thread_id):
    print(f"Thread {thread_id} starting...")
    time.sleep(1)
    print(f"Thread {thread_id} finishing...")

threads = []

for i in range(3):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All threads completed.")
