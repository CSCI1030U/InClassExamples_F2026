import asyncio 
import time 

async def download(name, seconds):
    print(f'started {name}')
    await asyncio.sleep(seconds)
    print(f'completed {name}')
    return name 

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        download('A', 2),
        download('B', 1),
        download('C', 3),
    )
    print(f'{results = }')
    end = time.perf_counter()
    print(f'total time: {end - start:.1f} seconds')

asyncio.run(main())
# main()