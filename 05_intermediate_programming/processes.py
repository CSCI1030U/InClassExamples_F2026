import time 
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def count_primes(limit):
    total = 0
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n ** 0.5 ) + 1)):
            total += 1
    return total 

TASKS = [120_000] * 4

def timed(label, run):
    start = time.perf_counter()
    result = run()
    end = time.perf_counter()
    print(f'{label:11} {end - start:5.1f}s')

def sequential():
    return [count_primes(n) for n in TASKS]

def threads():
    return list(ThreadPoolExecutor(4).map(count_primes, TASKS))

def processes():
    return list(ProcessPoolExecutor(4).map(count_primes, TASKS))

if __name__ == '__main__':
    timed('sequential', sequential)
    timed('threads', threads)
    timed('processes', processes)
