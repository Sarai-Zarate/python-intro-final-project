import requests

API_URL = "https://openlibrary.org/search.json"  # Replace with your chosen API endpoint



def fetch_books(search_type, search_text):
    """Fetch books from Open Library. Returns a list of book dicts, or an empty list on failure."""
    params = {"fields": "title,author_name,first_publish_year,number_of_pages_median","limit":30}
    params[search_type] = search_text
   
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["docs"]
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def clean_books(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    pass


def show_books(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_books("author", "tolkien")
    print(len(data))
    if not data:
        return

    records = clean_books(data)
    show_books(records)


if __name__ == "__main__":
    main()
