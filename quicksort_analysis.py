import random
import time

# ---------------------------------------------------------------------------
# Standard Randomized QuickSort – single random pivot
# ---------------------------------------------------------------------------

def randomized_quicksort(arr, lo, hi, comparisons):
    if lo < hi:
        pivot_idx, comparisons = randomized_partition(arr, lo, hi, comparisons)
        comparisons = randomized_quicksort(arr, lo, pivot_idx - 1, comparisons)
        comparisons = randomized_quicksort(arr, pivot_idx + 1, hi, comparisons)
    return comparisons


def randomized_partition(arr, lo, hi, comparisons):
    pivot_idx = random.randint(lo, hi)
    arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1, comparisons


# ---------------------------------------------------------------------------
# Median-of-Three QuickSort
# ---------------------------------------------------------------------------

def median_of_three_quicksort(arr, lo, hi, comparisons):
    if lo < hi:
        pivot_idx, comparisons = median_of_three_partition(arr, lo, hi, comparisons)
        comparisons = median_of_three_quicksort(arr, lo, pivot_idx - 1, comparisons)
        comparisons = median_of_three_quicksort(arr, pivot_idx + 1, hi, comparisons)
    return comparisons


def median_of_three_partition(arr, lo, hi, comparisons):
    mid = (lo + hi) // 2

    # Sort lo, mid, hi so arr[mid] is the median (3 comparisons)
    comparisons += 3
    if arr[lo] > arr[mid]:
        arr[lo], arr[mid] = arr[mid], arr[lo]
    if arr[lo] > arr[hi]:
        arr[lo], arr[hi] = arr[hi], arr[lo]
    if arr[mid] > arr[hi]:
        arr[mid], arr[hi] = arr[hi], arr[mid]

    # Place median at hi-1 (classic M3 trick)
    arr[mid], arr[hi] = arr[hi], arr[mid]
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1, comparisons


# ---------------------------------------------------------------------------
# Experiment runner
# ---------------------------------------------------------------------------

def run_trials(sort_fn, n=1000, trials=100):
    all_comparisons = []
    total_time = 0.0

    for _ in range(trials):
        arr = list(range(n))
        random.shuffle(arr)

        start = time.perf_counter()
        comps = sort_fn(arr, 0, n - 1, 0)
        end = time.perf_counter()

        all_comparisons.append(comps)
        total_time += (end - start) * 1000  # ms

    return {
        "avg": sum(all_comparisons) / trials,
        "min": min(all_comparisons),
        "max": max(all_comparisons),
        "runtime_ms": total_time / trials,
    }


if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(10000)

    random.seed(42)
    N = 1000
    TRIALS = 100

    print(f"Running {TRIALS} trials each, n = {N} ...\n")

    rqs = run_trials(randomized_quicksort, N, TRIALS)
    m3s = run_trials(median_of_three_quicksort, N, TRIALS)

    print("=" * 60)
    print(f"{'Metric':<28} {'Standard RQS':>14} {'Median-of-3':>14}")
    print("=" * 60)
    print(f"{'Average Comparisons':<28} {rqs['avg']:>14.1f} {m3s['avg']:>14.1f}")
    print(f"{'Minimum Comparisons':<28} {rqs['min']:>14} {m3s['min']:>14}")
    print(f"{'Maximum Comparisons':<28} {rqs['max']:>14} {m3s['max']:>14}")
    print(f"{'Observed Runtime (ms)':<28} {rqs['runtime_ms']:>14.3f} {m3s['runtime_ms']:>14.3f}")
    print("=" * 60)

    pct_reduction = (rqs['avg'] - m3s['avg']) / rqs['avg'] * 100
    print(f"\nComparison reduction (avg): {pct_reduction:.2f}%")

    rqs_gap = rqs['max'] - rqs['min']
    m3s_gap = m3s['max'] - m3s['min']
    print(f"Standard RQS gap (max-min): {rqs_gap}")
    print(f"Median-of-3  gap (max-min): {m3s_gap}")

    n2 = N * N
    print(f"\nO(n^2) threshold for n={N}: {n2:,}")
    print(f"Standard RQS max comparisons: {rqs['max']:,}")
    print(f"Median-of-3  max comparisons: {m3s['max']:,}")
