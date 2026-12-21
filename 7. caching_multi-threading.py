# Now here the problem with this approach is though it solves the thundering herd problem but it also introduces a new problem where if multiple threads are trying to access the cache for different keys then they will have to wait for the lock to be released which will lead to performance degradation. 
# So we can use a more efficient approach where we can use a separate lock for each key in the cache so that multiple threads can access the cache for different keys concurrently without waiting for each other.
# Continued: thread8.py

import threading
import time
# shared resource that will be accessed by multiple threads
cache = {} 
cache_lock = threading.Lock()  # Lock to synchronize access to the cache

def fetch_data_db(key):
    # Simulate a database fetch with a delay
    time.sleep(1)
    return f"Data for {key}"

# So here lets say if we do not use locks so if multiple threads are trying to access the cache and fetch data for the same key at the same time then it will lead to race condition where multiple threads will try to fetch data from database for the same key and it will lead to multiple database calls for the same key which is not efficient.
# This is also called as cache stampede or thundering herd problem.

def get_data(key, thread_name):
  with cache_lock:  # Using a lock to synchronize access to the cache
    # CHECK
    if key in cache:
        print(f"Fetching data by {thread_name} for key: {key} from cache...")
        return cache[key]
    # ACT
    print(f"Fetching data by {thread_name} for key: {key} from database...")
    data = fetch_data_db(key)
    print(f"Data fetched by {thread_name} for key: {key}: {data}")
    cache[key] = data
    return data

start = time.perf_counter()

t1 = threading.Thread(target=get_data, args=("key1","t1"))
t2 = threading.Thread(target=get_data, args=("key1","t2"))
t3 = threading.Thread(target=get_data, args=("key1","t3"))
t4 = threading.Thread(target=get_data, args=("key2","t4"))
t5 = threading.Thread(target=get_data, args=("key2","t5"))

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()

t1.join()
t2.join()
t3.join()
t4.join()
t5.join()

finish = time.perf_counter()

print("All threads have completed.")
print(f"Completed in {round(finish-start, 2)} seconds ...")



