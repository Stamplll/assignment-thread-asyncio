import asyncio
import time

async def fetch_task(name: str, delay: int) -> str:
    print(f"[{name}] start")
    await asyncio.sleep(delay)
    print(f"[{name}] done")
    return f"{name} finished"

async def main():
    start = time.time()
    results = await asyncio.gather(
        fetch_task("task-1", 2),
        fetch_task("task-2", 3),
        fetch_task("task-3", 1),
    )
    print("Results:", results)
    print("Total time:", round(time.time() - start, 2), "sec")

if __name__ == "__main__":
    asyncio.run(main())