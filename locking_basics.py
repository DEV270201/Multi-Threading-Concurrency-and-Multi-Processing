# using Locks to synchronize access to shared resources in a multi-threaded environment. Locks are used to prevent race conditions and ensure that only one thread can access a shared resource at a time.

import threading
import time
from concurrent.futures import ThreadPoolExecutor

THREADS = 10
INCREMENT_PER_THREAD = 9998
counter = 0
counter_lock = 0

#this is a simple example of race condition where multiple threads are trying to increment the same counter variable without any synchronization mechanism. This can lead to unexpected results as the threads may read and write to the counter variable simultaneously, causing some increments to be lost.
def increment():
    global counter
    for _ in range(INCREMENT_PER_THREAD):
        current = counter
        time.sleep(0)  # Simulate some work being done
        counter = current + 1

# Here we are using a lock to synchronize access to the counter variable. Each thread will acquire the lock before incrementing the counter and release it afterward. This ensures that only one thread can modify the counter at a time, preventing race conditions and ensuring that all increments are accounted for.
def increment_with_lock(lock):
    global counter_lock
    for _ in range(INCREMENT_PER_THREAD):
       # this is the critical section where we are trying to increment the counter variable and we want to make sure that only one thread can access this section at a time so we will use a lock to synchronize access to the counter variable. Each thread will acquire the lock before incrementing the counter and release it afterward. This ensures that only one thread can modify the counter at a time, preventing race conditions and ensuring that all increments are accounted for.
        with lock: #this internally uses lock.acquire and lock.release .... we can use those methods individually when we want some custom code around acquiring lock or setting some timeout for acquiring lock etc
            current = counter_lock
            time.sleep(0)  # Simulate some work being done
            counter_lock = current + 1

def code_without_lock():
    print("Starting threads without lock...")
    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = [executor.submit(increment) for _ in range(THREADS)]
    print("Threads without lock completed.")

def code_with_lock():
    print("Starting threads with lock...")
    thread_lock = threading.Lock()
    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = [executor.submit(increment_with_lock, thread_lock) for _ in range(THREADS)]
    print("Threads with lock completed.")

if __name__ == "__main__":
    code_without_lock()
    code_with_lock()
    print(f"Expected counter value: {THREADS * INCREMENT_PER_THREAD}")
    print("Without Lock: ===============================")
    print(f"Final counter value: {counter}")
    print("==============================================")

    print("\nWith Lock: ==================================")
    print(f"Final counter value: {counter_lock}")
    print("==============================================")
