import random
import time
import sys
from sorting import merge_sort, quick_sort

sys.setrecursionlimit(20000)


def run_benchmark():
    print("--- Результати для скріншоту (20 випадкових значень) ---")
    demo_data = [random.randint(-100, 100) for _ in range(20)]

    print("Згенеровані значення:")
    print(" ".join(map(str, demo_data)))

    merge_demo = merge_sort(demo_data.copy())
    print("Значення після роботи Merge Sort:")
    print(" ".join(map(str, merge_demo)))

    quick_demo = quick_sort(demo_data.copy())
    print("Значення після роботи Quick Sort:")
    print(" ".join(map(str, quick_demo)))

    print("\n" + "=" * 50 + "\n")

    print("--- Порівняння часу виконання (10 000 елементів) ---")
    data = [random.randint(-100000, 100000) for _ in range(10000)]
    data_for_merge = data.copy()
    data_for_quick = data.copy()

    start_time = time.time()
    merge_res = merge_sort(data_for_merge)
    merge_time = time.time() - start_time
    print(f"Merge Sort виконався за: {merge_time:.4f} секунд (Успішно: {merge_res == sorted(data)})")

    start_time = time.time()
    quick_res = quick_sort(data_for_quick)
    quick_time = time.time() - start_time
    print(f"Quick Sort виконався за: {quick_time:.4f} секунд (Успішно: {quick_res == sorted(data)})")


if __name__ == "__main__":
    run_benchmark()