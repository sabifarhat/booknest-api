"""
Sync versus async
Fetch the book count (numFound) for several subjects two ways:
- sync: one request after another
- async: all requests together with asyncio.to_thread + asyncio.gather
API calls mostly wait on the server, so async overlaps the waiting and is faster.
"""

import asyncio
import time

import requests

from api_call import BASE_URL, HEADERS

SUBJECT = ["python", "history", "data", "science", "romance", "mystery"]


# One API call: how many books match this subject?
def fetch_count(subject):
    url = f"{BASE_URL}?q={subject}&limit=1"
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        text = r.json()
        count = text.get("numFound", 0)
        return subject, count
    except Exception as error:
        print("API error:", subject, error)
        return subject, None


# Sync: one subject after another
def run_sync():
    results = []
    for subject in SUBJECT:
        result = fetch_count(subject)
        results.append(result)
    return results


# Async: all subjects at the same time
async def run_async():
    tasks = []
    for subject in SUBJECT:
        task = asyncio.to_thread(fetch_count, subject)
        tasks.append(task)
    results = await asyncio.gather(*tasks)
    return results


if __name__ == "__main__":
    start = time.perf_counter()
    sync_results = run_sync()
    sync_time = time.perf_counter() - start

    start = time.perf_counter()
    async_results = asyncio.run(run_async())
    async_time = time.perf_counter() - start

    print("Book count per subject:")
    for subject, count in async_results:
        print(f"  {subject:<10} {count}")

    print("\nSYNC time :", round(sync_time, 2), "seconds")
    print("ASYNC time:", round(async_time, 2), "seconds")