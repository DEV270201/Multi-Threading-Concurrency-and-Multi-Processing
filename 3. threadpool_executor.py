import time
import concurrent.futures

# Here our function is executed concurrently using threads, which means that each function call will start immediately without waiting for the previous one to finish. This results in a total execution time that is approximately equal to the longest individual sleep time.

start = time.perf_counter()

def my_function(seconds):
    print(f'Sleeping for {seconds} ....')
    time.sleep(seconds)
    # print(f"Done Sleeping: {seconds} seconds")

    if seconds == 3:
        raise ValueError("This is an exception for seconds = 3")
    return f"Done Sleeping: {seconds} seconds"

with concurrent.futures.ThreadPoolExecutor() as executor:
    print("Maximum workers available: ", executor._max_workers)
    secs = [5,4,3,2,1]
    threads = [executor.submit(my_function, sec) for sec in secs]
    for task in concurrent.futures.as_completed(threads):
        try:
            print(f"Thread completed: {task.result()}") # exception is only raised when called the result of the threads
        except Exception as e:
            print(f"Exception Occurred for the task: {e}")


finish = time.perf_counter()

print(f"Completed in {round(finish-start, 2)} seconds ...")