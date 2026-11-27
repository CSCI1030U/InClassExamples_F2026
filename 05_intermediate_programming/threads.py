import time 
from concurrent.futures import ThreadPoolExecutor

def fetch(url):
    time.sleep(1)
    return f'{url} -> 200 OK'

urls = ['http://example1.com', 'http://example2.com']

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(fetch, urls))
print(f'{results = }')
end = time.perf_counter()
print(f'2 fetches in {end - start:.1f} seconds')