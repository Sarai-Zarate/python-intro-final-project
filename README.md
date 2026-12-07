 # Open Library Book Search

Search a library of books by title or author to return title, author, first year published, and number of pages. It is sorted from greatest
number of pages to smallest number of pages.

## API
This project uses the [Open Library Search](https://openlibrary.org/developers/api)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Sarai-Zarate/python-intro-final-project
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

User has three options, 1)search by title, 2)search by author, 3)quit. When user selects either 1 or 2, they are prompted
to type the title or author. A result of up to 30 books will populate.

## CLI Interactions

- **Search by book title** — type part of a title or in full to get the top 30 best matches.
- **Search by author** — type an author's name to see a list of that author's books.
- **Sorted books**  — the list of books reports the longest books first. Books with page numbers unknown appear last with the word Unknown

# Extension track
Data pipeline. Export the cleaned data to a well-structured CSV using csv.DictWriter