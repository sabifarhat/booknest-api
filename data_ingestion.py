from  api_call import get_books  
SUBJECT = "python"
MAX_PAGES = 5



def full_load(subject):
    """Page through the WHOLE feed until there is no next page."""
    all_books = []
    page = 1
    while True:
        books = get_books(subject, page)
        if not books:
            break
        all_books.extend(books)
        print(f"  ... pulled page at page={page}, running total {len(all_books)}")
        page += 1
        if page > MAX_PAGES:
            break
    return all_books

# Watermark
def get_watermark(books):
    
    # years_data = [books[i]['year'] for i in books]
    years_data = [i.get('year') for i in books if i.get('year') is not None]
    
    unique_year = set(years_data)
    print(unique_year)
    watermark = max(unique_year)
    return watermark

# Incremental filter


if __name__ == "__main__":
    books = full_load(SUBJECT)
    print("FULL LOAD:", len(books), "books")

    latest_year = get_watermark(books)
    print(latest_year)

    # Demo only: we just took the max year from these same books, so nothing is newer
    # than it. Pretending the last run's watermark was 5 years older lets us show
    # that the incremental filter (year > watermark) really works.

    demo_watermark = latest_year - 5 
    new_books = [b for b in books if b.get("year") is not None and b.get("year") > demo_watermark ]
    print(f"INCREMENTAL (demo): {len(new_books)} books newer than {demo_watermark}")


