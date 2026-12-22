# Here it solved the problem of thundering herd problem and also it allows multiple threads to access the cache for different keys concurrently without waiting for each other.
# In production systems, we usually do not use locks for each and every key but use a more efficient approach of maybe bucketing the keys and using locks for each bucket .... this would make some threads wait but its a tradeoff that we make against managing memory and computaion against every key approaach.

import threading
import time
# shared resource that will be accessed by multiple threads
cache = {} 
cache_keys_locks = {}  # Dictionary to hold locks for each key in the cache
cache_keys_locks_lock = threading.Lock()  # Lock to synchronize access to the cache_keys_locks dictionary

def fetch_data_db(key):
    # Simulate a database fetch with a delay
    time.sleep(1)
    return f"Data for {key}"

# First we acquire the lock for the dictionaory keeping track of locks on the keys and then we fetch the corresponding result from the cache or the database.
def get_key_lock(key):
    with cache_keys_locks_lock:
        if key not in cache_keys_locks:
            cache_keys_locks[key] = threading.Lock()
        return cache_keys_locks[key]

def get_data(key, thread_name):
  # Here we are using a separate lock for each key in the cache so that multiple threads can access the cache for different keys concurrently without waiting for each other.
  with get_key_lock(key):  # Using a lock to synchronize access to the cache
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