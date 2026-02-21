import time
from concurrent.futures import ThreadPoolExecutor

def download_file(name: str, delay: int) -> str:
    print(f"[{name}] start")
    time.sleep(delay)
    print(f"[{name}] done")
    return f"{name} finished"

def main():
    start = time.time()
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(
            download_file,
            ["file-1", "file-2", "file-3"],
            [2, 3, 1]
        ))
    print("Results:", results)
    print("Total time:", round(time.time() - start, 2), "sec")

if __name__ == "__main__":
    main()