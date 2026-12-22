import time

# Here our function is executed sequentially, which means that each function call will wait for the previous one to finish before starting. This results in a total execution time that is the sum of all the sleep times.

start = time.perf_counter()

def my_function(seconds):
    print(f'Sleeping for {seconds} ....')
    time.sleep(seconds)
    print(f"Done Sleeping: {seconds} seconds")


my_function(2)
my_function(2)
my_function(2)
my_function(2)
my_function(2)

finish = time.perf_counter()

print(f"Completed in {round(finish-start, 2)} seconds ...")