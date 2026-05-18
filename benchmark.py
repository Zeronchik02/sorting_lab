import random
import time
import sys
from sorting import merge_sort, quick_sort

sys.setrecursionlimit(20000)


def run_benchmark():
    data = [random.randint(-100000, 100000) for _ in range(10000)]

    data_for_merge = data.copy()
    data_for_quick = data.copy()

    print(f"Запуск бенчмарку для {len(data)} елементів...\n")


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