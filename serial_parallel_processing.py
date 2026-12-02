"""
Serial versus parallel
A CPU-heavy scoring job for each genre, run two ways:
- serial: one genre after another on one core
- parallel: genres spread across all cores with ProcessPoolExecutor + pool.map
Heavy calculation (CPU work) is where parallel helps.
"""

import os
import time
from concurrent.futures import ProcessPoolExecutor

GENRES = ["Fiction", "Mystery", "Romance", "Sci-Fi",
          "History", "Self-Help", "Biography", "Children"]
BOOKS_PER_GENRE = 150_000


# Heavy maths for one genre - just to keep the CPU busy
def score_genre(genre):
    total = 0
    for i in range(BOOKS_PER_GENRE):
        score = 0
        for step in range(40):
            score += (i * step * len(genre)) % 97
        total += score % 5
    return genre, total


# Serial: one genre after another
def run_serial():
    results = []
    for genre in GENRES:
        result = score_genre(genre)
        results.append(result)
    return results


# Parallel: all genres at the same time, across cores
def run_parallel():
    cores = os.cpu_count()
    with ProcessPoolExecutor(max_workers=cores) as pool:
        results = list(pool.map(score_genre, GENRES))
    return results


if __name__ == "__main__":
    print("CPU cores on this machine:", os.cpu_count())

    start = time.perf_counter()
    serial_results = run_serial()
    serial_time = time.perf_counter() - start

    start = time.perf_counter()
    parallel_results = run_parallel()
    parallel_time = time.perf_counter() - start

    print("\nScore per genre:")
    for genre, score in parallel_results:
        print(f"  {genre:<10} {score}")

    print("\nSERIAL time  :", round(serial_time, 2), "seconds")
    print("PARALLEL time:", round(parallel_time, 2), "seconds")
    print("Results match:", serial_results == parallel_results)