from typing import Dict

Book = Dict[str, object]   # title, author, isbn, available
Library = Dict[str, Book]  # مفتاحها الـ ISBN

def add_book(library: Library, title: str, author: str, isbn: str) -> None:
    """Add a new book if ISBN not present."""
    if isbn in library:
        print(f"Book with ISBN {isbn} already exists.")
        return
    library[isbn] = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "available": True,
    }

def remove_book(library: Library, isbn: str) -> None:
    """Remove a book by ISBN."""
    if isbn not in library:
        print(f"Book with ISBN {isbn} does not exist.")
        return
    del library[isbn]

def check_out_book(library: Library, isbn: str) -> None:
    """Mark a book as checked out (available=False)."""
    book = library.get(isbn)
    if not book:
        print(f"Book with ISBN {isbn} does not exist.")
        return
    if not book["available"]:
        print(f"Book '{book['title']}' is already checked out.")
        return
    book["available"] = False

def return_book(library: Library, isbn: str) -> None:
    """Mark a book as returned (available=True)."""
    book = library.get(isbn)
    if not book:
        print(f"Book with ISBN {isbn} does not exist.")
        return
    book["available"] = True

def display_books(library: Library) -> None:
    if not library:
        print("No books in the library.")
        return
    for isbn, book in sorted(library.items(), key=lambda kv: kv[1]["title"]):
        status = "Available" if book["available"] else "Checked out"
        print(f"{book['title']} by {book['author']} (ISBN: {isbn}) - {status}")
    print()
