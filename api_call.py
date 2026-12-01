"""

APIs. Write a function get_books(subject, page) that calls the Open Library
search API with requests and returns a list of books, each with its title, author, 
first publish year and rating. Give the call a timeout and wrap it in try/except so a failed call does not crash the script.
Acceptance criteria: get_books returns a list of book dicts; the request has a timeout and error handling; 
running the script prints a few books.

"""

import requests
import json

# Variables 
BASE_URL = "https://openlibrary.org/search.json"
FIELDS = "title,author_name,first_publish_year,ratings_average"
HEADERS = {"User-Agent": "booknest-user"}
OFFLINE_FILE = "data/starter/offline_books.json"

# Helper function to format the output
def clean_book(doc):
    # """Turn one raw API book into a tidy dict with the 4 fields we need."""
   
    return {
        "title": doc.get("title", "Unknown"),
        "author": ", ".join(doc.get("author_name") or ["Unknown"]),
        "year": doc.get("first_publish_year"),
        "rating": doc.get("ratings_average"),
    }

def load_offline_books():
    """Backup: read the local sample if the API can't be reached."""
    with open(OFFLINE_FILE, encoding="utf-8") as f:
          raw_books = json.load(f)
    return [clean_book(d) for d in raw_books]

# Get books from the api
def get_books(subject, page):
    url = f"{BASE_URL}?q={subject}&page={page}&limit=10&fields={FIELDS}"
    print(url)
    try:
            r = requests.get(url , headers=HEADERS, timeout=10)
            text = r.json()
            raw_books = text.get("docs", [])
            return [clean_book(d) for d in raw_books]
    except Exception as error :
            print("API error:", error, f'offline book list')
            return load_offline_books()



if __name__ == "__main__":
      print(get_books("python",2))