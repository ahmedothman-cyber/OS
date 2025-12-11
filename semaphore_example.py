# -----------------------------------------
# أحمد محمود عثمان محمد – 23012707
# Semaphore Example
# -----------------------------------------

import threading
import time

semaphore = threading.Semaphore(2)

def access_resource(thread_id):
    print(f"Thread {thread_id} waiting to enter...")
    with semaphore:
        print(f"Thread {thread_id} entered!")
        time.sleep(2)
        print(f"Thread {thread_id} exiting...")

threads = []

for i in range(5):
    t = threading.Thread(target=access_resource, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Semaphore example completed.")
