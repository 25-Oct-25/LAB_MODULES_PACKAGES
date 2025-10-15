# librarian.py

# Function to add a new book
def add_book(library, title, author, isbn):
    if isbn in library:
        print("This book already exists in the library.")
    else:
        library[isbn] = {
            "title": title,
            "author": author,
            "isbn": isbn,
            "available": True
        }
        print(f"Book '{title}' added successfully.")

# Function to remove a book
def remove_book(library, isbn):
    if isbn in library:
        removed = library.pop(isbn)
        print(f"Book '{removed['title']}' removed successfully.")
    else:
        print("Book not found.")

# Function to check out a book 
def check_out_book(library, isbn):
    if isbn in library:
        if library[isbn]["available"]:
            library[isbn]["available"] = False
            print(f"You checked out '{library[isbn]['title']}'.")
        else:
            print("Sorry, this book is already checked out.")
    else:
        print("Book not found.")

# Function to return a book 
def return_book(library, isbn):
    if isbn in library:
        library[isbn]["available"] = True
        print(f"Book '{library[isbn]['title']}' returned successfully.")
    else:
        print("Book not found.")

# Function to display all books
def display_books(library):
    print("\nLibrary Collection:")
    for book in library.values():
        status = "Available" if book["available"] else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {book['isbn']}) - {status}")
    print()
