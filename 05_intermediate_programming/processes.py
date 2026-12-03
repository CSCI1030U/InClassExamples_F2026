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

# just for testing out map
def to_celcius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

if __name__ == '__main__':
    timed('sequential', sequential)  # one after the other
    timed('threads', threads)        # each in its own thread
    timed('processes', processes)    # each in its own process

    # showing map() in a different context
    # calls the function on every item in the list
    temps_fahrenheit = [-10,0,10,20,30,40,50,60,70,80,90,100]
    temps_celcius = map(to_celcius, temps_fahrenheit)
    print(f'{list(temps_celcius) = }')
