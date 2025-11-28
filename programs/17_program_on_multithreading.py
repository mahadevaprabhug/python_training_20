"""
multithreading: NOT Parallel execution in python
    https://docs.python.org/3/library/threading.html

multiprocessing: Parallel execution in python
    https://docs.python.org/3/library/multiprocessing.html
"""

"""
When we run any program, it will create ONE-PROCESS and execute.

We can split one-program / one-process into multiple pieces and we can run parallelly
to increase the performance. Each piece is called thread
"""

"""
In python,
multithreading is NOT parallel
"""

"""
multithreading is NOT parallel then why they supported multithreading?

During any IO operations/like processing files/db/APIs, during that time
due some reason thread will be waiting for some resources. if we are using
multithreading if thread is waiting for some resource then interpreter
will take another for execution instead of waiting till it get resource.

FINALLY, in multithreading, we can utilize waiting time of some thread which is
waiting for some resources. 
"""

print("WITHOUT using multithreading")
print("-"*20)
# ----------------
import time

start_time = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)

L = [10, 20, 30, 40, 50]

my_square_function(L)
my_cube_function(L)

end_time = time.time()

print("Total time:", end_time - start_time)

print("#"*40, end="\n\n")
################################

print("USING multithreading")
print("-"*20)
# ----------------
import time

start_time = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)

L = [10, 20, 30, 40, 50]

from threading import Thread

my_thread_1 = Thread(target=my_square_function, args=(L,))
my_thread_2 = Thread(target=my_cube_function, args=(L,))

my_thread_1.start()
my_thread_2.start()
# start() method will just start the thread and go to next, it will not wait for thread to complete

# Make both thread to wait here, till completes its execution
my_thread_1.join()
my_thread_2.join()

end_time = time.time()

print("Total time:", end_time - start_time)

print("#"*40, end="\n\n")
################################

print("PROVIDED DELAY: WITHOUT using multithreading")
print("-"*20)
# ----------------
import time

start_time = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)

L = [10, 20, 30, 40, 50]

my_square_function(L)
my_cube_function(L)

end_time = time.time()

print("Total time:", end_time - start_time)

print("#"*40, end="\n\n")
################################

print("PROVIDED DELAY: USING multithreading")
print("-"*20)
# ----------------
import time

start_time = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)

L = [10, 20, 30, 40, 50]

from threading import Thread

my_thread_1 = Thread(target=my_square_function, args=(L,))
my_thread_2 = Thread(target=my_cube_function, args=(L,))

my_thread_1.start()
my_thread_2.start()
# start() method will just start the thread and go to next, it will not wait for thread to complete

# Make both thread to wait here, till completes its execution
my_thread_1.join()
my_thread_2.join()

end_time = time.time()

print("Total time:", end_time - start_time)

print("#"*40, end="\n\n")
################################
