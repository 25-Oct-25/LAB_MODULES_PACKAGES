# librarian.py

def add_book(library, title, author, isbn):
    """Add a new book to the library."""
    if isbn in library:
        print(f"Book with ISBN {isbn} already exists.")
        return
    library[isbn] = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "available": True
    }

def remove_book(library, isbn):
    """Remove a book from the library by ISBN."""
    if isbn in library:
        del library[isbn]
    else:
        print(f"No book found with ISBN {isbn}.")

def check_out_book(library, isbn):
    """Check out a book (set available to False)."""
    if isbn not in library:
        print(f"No book found with ISBN {isbn}.")
    elif not library[isbn]["available"]:
        print(f"Book '{library[isbn]['title']}' is already checked out.")
    else:
        library[isbn]["available"] = False

def return_book(library, isbn):
    """Return a book (set available to True)."""
    if isbn not in library:
        print(f"No book found with ISBN {isbn}.")
    else:
        library[isbn]["available"] = True

def display_books(library):
    """Print all books in the library in a formatted way."""
    for book in library.values():
        status = "Available" if book["available"] else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {book['isbn']}) - {status}")
    print()  # Empty line for readability