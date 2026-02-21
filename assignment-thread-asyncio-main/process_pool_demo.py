import time
from concurrent.futures import ProcessPoolExecutor

def count_primes(n: int) -> int:
    def is_prime(x: int) -> bool:
        if x < 2:
            return False
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                return False
        return True

    return sum(1 for i in range(n) if is_prime(i))

def main():
    start = time.time()
    tasks = [50000, 52000, 54000]

    with ProcessPoolExecutor() as executor:
        results = list(executor.map(count_primes, tasks))

    print("Results:", results)
    print("Total time:", round(time.time() - start, 2), "sec")

if __name__ == "__main__":
    main()