import threading 
import time

NUM_THREADS = 4
ITERATIONS = 1000

def add_many():
    global counter 

    for _ in range(ITERATIONS):
        current = counter 
        time.sleep(0)
        counter = current + 1

def add_many_safe():
    global counter 

    for _ in range(ITERATIONS):
        with lock:
            current = counter 
            time.sleep(0)
            counter = current + 1 

def run(target):
    global counter 

    counter = 0
    threads = [threading.Thread(target=target) for _ in range(NUM_THREADS)]
    # threads = []
    # for _ in range(NUM_THREADS):
    #     new_thread = threading.Thread(target=target)
    #     threads.append(new_thread)

    for t in threads:
        t.start()
    
    for t in threads:
        t.join()

    return counter 

lock = threading.Lock()
print(f'expected:     {NUM_THREADS * ITERATIONS}') # 4000
print(f'without lock: {run(add_many)}')            # ~1000
print(f'with lock:    {run(add_many_safe)}')       # 4000

