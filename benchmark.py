import time
from sorts import bubble_sort
from merge import merge_sort
import generators

REPEATS = 5
SIZES = [100, 1000, 10000]

def measure(func, data):
    total = 0
    for i in range(REPEATS):
        copy = list(data)  
        start = time.perf_counter()
        func(copy)
        end = time.perf_counter()
        total = total + (end - start)
    return total / REPEATS


def run():
    gen_list = [
        ("случайный", generators.gen_random),
        ("отсортированный", generators.gen_sorted),
        ("обратный", generators.gen_reverse),
        ("почти отсортированный", generators.gen_almost_sorted),
        ("много дубликатов", generators.gen_duplicates),
    ]

    print("| Генератор | Размер | Пузырёк, сек | Слияние, сек |")
    print("|---|---|---|---|")

    for gen_name, gen_func in gen_list:
        for size in SIZES:
            data = gen_func(size, seed=42) 
            t1 = measure(bubble_sort, data)
            t2 = measure(merge_sort, data)
            print("|", gen_name, "|", size, "|", round(t1, 4), "|", round(t2, 4), "|")

if __name__ == "__main__":
    run()
