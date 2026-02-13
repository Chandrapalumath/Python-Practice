import asyncio

async def hello():
    print("Hello")
    await asyncio.sleep(2)
    print("World")

async def printer():
    for i in range(3):
        print("Hii", i)
        await asyncio.sleep(1)

async def main():
    await asyncio.gather(hello(), printer())

asyncio.run(main())
