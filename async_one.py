import asyncio


async def run(path):
    print(f"this is {path}")
    await asyncio.sleep(2)
    print(f"{path} is the end...")


async def main():
    await asyncio.gather(
        run("nlg"),run("hyd"), run("dlh")
    )
    
asyncio.run(main())