import time
import threading

# Here our function is executed concurrently using threads, which means that each function call will start immediately without waiting for the previous one to finish. This results in a total execution time that is approximately equal to the longest individual sleep time.

start = time.perf_counter()

def my_function(seconds):
    print(f'Sleeping for {seconds} ....')
    time.sleep(seconds)
    print(f"Done Sleeping: {seconds} seconds")


# t1 = threading.Thread(target=my_function, args=[2])
# t2 = threading.Thread(target=my_function, args=[2])
# t3 = threading.Thread(target=my_function, args=[2])
# t4 = threading.Thread(target=my_function, args=[2])
# t5 = threading.Thread(target=my_function, args=[2])

# t1.start()
# t2.start()
# t3.start()
# t4.start()
# t5.start()

# t1.join()
# t2.join()
# t3.join()
# t4.join()
# t5.join()

# the above code is diffcult to maintain if there are multiple threads that are getting created so we can use a for loop to create threads and start them

threads = []
for _ in range(5):
    t = threading.Thread(target=my_function, args=[2])
    t.start()
    print(f"Thread Object: {t}")
    threads.append(t)
    # if here I write join then it will wait for the thread to finish before starting the next one which is not what we want so we will join all the threads after starting them all

for t in threads:
    t.join()

print("All threads have completed.")
# threads[0].start(). Threads once joined cannot be started again
# threads[0].join()
finish = time.perf_counter()

print(f"Completed in {round(finish-start, 2)} seconds ...")