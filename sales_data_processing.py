"""
File streaming and memory optimization
Part A: stream sales.csv in chunks and total revenue by genre,
        without ever loading the whole file into memory.
Part B: take one chunk, shrink it with float32 and category types,
        and compare memory before and after.
"""

import pandas as pd

SALES_FILE = "data/sales.csv"
CHUNK_SIZE = 50_000


# Part A: running revenue total per genre, one chunk at a time
def revenue_by_genre():
    reader = pd.read_csv(SALES_FILE, chunksize=CHUNK_SIZE)
    totals = {}
    for chunk in reader:
        chunk["revenue"] = chunk["price"] * chunk["quantity"]
        total_rev = chunk.groupby("genre")["revenue"].sum()
        for genre, amount in total_rev.items():
            if genre not in totals:
                totals[genre] = round(amount, 2)
            else:
                totals[genre] = round(totals[genre] + amount, 2)
    return totals


# Memory of a DataFrame in MB
def memory_mb(df):
    return df.memory_usage(deep=True).sum() / 1024 ** 2


# Part B: smaller data types for one chunk
def shrink_chunk(df):
    df["price"] = df["price"].astype("float32")
    df["rating"] = df["rating"].astype("float32")
    df["genre"] = df["genre"].astype("category")
    df["city"] = df["city"].astype("category")
    df["payment_type"] = df["payment_type"].astype("category")
    return df


if __name__ == "__main__":
    print("Revenue by genre (streamed in chunks of 50,000 rows):")
    totals = revenue_by_genre()
    for genre, amount in totals.items():
        print(f"  {genre:<12} {amount:,.2f}")

    reader2 = pd.read_csv(SALES_FILE, chunksize=CHUNK_SIZE)
    df_chunk_1 = next(reader2)

    print("\nTypes before:\n", df_chunk_1.dtypes)
    before = memory_mb(df_chunk_1)

    df_chunk_1 = shrink_chunk(df_chunk_1)

    print("\nTypes after:\n", df_chunk_1.dtypes)
    after = memory_mb(df_chunk_1)

    print("\nMemory before:", round(before, 2), "MB")
    print("Memory after :", round(after, 2), "MB")
    print("Saved        :", round((1 - after / before) * 100, 1), "%")