# Booknest API & Data Processing

Python scripts for a small online bookstore's data work: pulling book data from the Open Library API, paging and incremental loads, async API calls, parallel processing, streaming a large sales file, memory optimization, and pytest tests.

## Setup

```
pip install -r requirements.txt
```

The API scripts need internet. If the API can't be reached, `api_call.py` falls back to `data/starter/offline_books.json`.

## How to run

| File | Command | What it does |
|---|---|---|
| `api_call.py` | `python api_call.py` | `get_books(subject, page)` calls the Open Library API and returns tidy book dicts (title, author, year, rating), with a timeout and error handling |
| `data_ingestion.py` | `python data_ingestion.py` | Pages through the API (with a page cap) for a full load, finds the watermark (newest publish year), and filters books newer than it (incremental) |
| `sync_async.py` | `python sync_async.py` | Gets the book count for 6 subjects one at a time (sync) and all together (async), and prints both timings |
| `serial_parallel_processing.py` | `python serial_parallel_processing.py` | Runs a CPU-heavy score per genre serially and across all CPU cores, prints both timings, and checks the results match |
| `sales_data_processing.py` | `python sales_data_processing.py` | Streams `data/sales.csv` in 50,000-row chunks to total revenue by genre, then shrinks one chunk with `float32` and `category` types (about 15 MB to 7 MB) |
| `test_pricing.py` | `pytest -v` | Tests the 4 money functions in `pricing.py`, including edge cases (0% and 100% discount, the 500 delivery threshold, under 100 for loyalty points) |

## Key learnings

- **Async vs parallel:** async is for **waiting** (API calls), where many requests overlap their waiting time. Parallel is for **heavy calculation**, where the work is split across CPU cores.
- **Streaming keeps memory flat:** only one chunk is in memory at a time, so memory use depends on the chunk size, not the file size.
- **Data types matter:** `category` for repeated text and `float32` for decimals cut memory by about half.
