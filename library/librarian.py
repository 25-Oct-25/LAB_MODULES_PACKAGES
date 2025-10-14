# librarian.py

def add_book(lib, title, author, isbn):
    if isbn in lib:
        print(f"Book with ISBN {isbn} already exists.")
    else:
        lib[isbn] = {'title': title, 'author': author, 'isbn': isbn, 'available': True}

# Remove a book from the library by ISBN.
def remove_book(lib, isbn):
    if isbn in lib:
        del lib[isbn]
    else:
        print(f"Book with ISBN {isbn} does not exist.")

def check_out_book(lib, isbn):
    if isbn not in lib:
        print(f"Book with ISBN {isbn} does not exist.")
    elif not lib[isbn]['available']:
        print(f"Book with ISBN {isbn} is not available.")
    else:
        lib[isbn]['available'] = False

def return_book(lib, isbn):
    if isbn not in lib:
        print(f"Book with ISBN {isbn} does not exist.")
    else:
        lib[isbn]['available'] = True

#Display all books in the library with their status
def display_books(lib):
    for b in lib.values():
        status = "Available" if b['available'] else "Checked Out"
        print(f"{b['title']} by {b['author']} (ISBN: {b['isbn']}) - {status}")
