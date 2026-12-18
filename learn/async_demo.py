import asyncio
import random

async def worker(name):
    delay = random.random()
    await asyncio.sleep(delay)
    print(name, 'finished after', round(delay, 2))
    return name, round(delay, 2)

async def main():
    results = await asyncio.gather(worker('a'), worker('b'), worker('c'))
    print('returned in argument order:', results)

asyncio.run(main())
