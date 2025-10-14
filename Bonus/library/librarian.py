

library = {}


def add_book(library: dict, title: str, author: str, isbn: str):
    """Add a new book to the library if ISBN does not already exist."""

    if isbn in library:
        print(f"⚠️ Book with ISBN {isbn} already exists in the library.")
    else:
        library[isbn]= {
            "title":title, 
            "author":author, 
            "isbn":isbn, 
            "available": True
        }
        print(f"'{title}' by {author} added successfully (ISBN: {isbn}).")



def remove_book(library: dict, isbn: str):
    """Remove a book from the library by its isbn."""

    if isbn in library:
        
        removed_book = library.pop(isbn)
        print(f"'{removed_book['title']}' has been removed from the library.")
    else:
        print(f"⚠️ Book with ISBN {isbn} not found in the library.")



def check_out_book(library: dict, isbn: str):
    """Mark a book as checked out (not available)."""
    if isbn not in library:
        print(f"⚠️ Book with ISBN {isbn} not found in the library.")
        return
    
    book = library[isbn]

    if "available" not in book:
        print(f"⚠️ Book '{book['title']}' has no availability status.")
        return

    if not book["available"]:
        print(f"'{book['title']}' is already checked out.")
    else:
        book["available"] = False
        print(f"📚 You have successfully checked out '{book['title']}'. Enjoy reading!")



def return_book(library: dict, isbn: str):
    """Return a book to the library (set available to True)."""
    if isbn not in library:
        print(f"⚠️ Book with ISBN {isbn} not found in the library.")
        return
    book = library[isbn]

    if book["available"]:
        print(f"'{book['title']}' is already available in the library.")
    else:
        book["available"] = True
        print(f"'{book['title']}' has been returned. It is now available!")



def display_books(library: dict):
    """Display all books in the library in a formatted way."""
    if not library:
        print("The library is empty.")
        return
    print("Library Books:\n")
    for isbn, book in library.items():
        status = "Available" if book.get("available", True) else "Checked out"
        print(f" - Title : {book.get('title', 'Unknown')}")
        print(f"   Author: {book.get('author', 'Unknown')}")
        print(f"   ISBN  : {isbn}")
        print(f"   Status: {status}\n")


