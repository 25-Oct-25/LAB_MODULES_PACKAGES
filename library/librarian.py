
def add_book(library, title: str, author: str, isbn: str):
    if isbn in library:
        print("Book with this ISBN already exists")
    else:
        library[isbn] = {
            "title": title,
            "author": author,
            "available": True
        }
        print(f'Book "{title}" added successfully.')

def remove_book(library, isbn: str):
    if isbn in library:
        library.pop(isbn)
        print("the book removed successfully")
    else:
        print("Book with this ISBN not found")

def check_out_book(library, isbn: str):
    if isbn in library:
        if library[isbn]['available'] == False:
            print("Book is already checked out")
        else:
            library[isbn]['available'] = False
            print("Book checked out successfully")
    else:
        print("Book with this ISBN not found")

def return_book(library, isbn: str):
    if isbn in library:
        if library[isbn]['available'] == False:
            library[isbn]['available'] = True
            print("Book returned successfully")
        else:
            print("Book is already returned.")
    else:
        print("Book with this ISBN not found")

def display_books(library):
    if not library:
        print("The library is empty")
    else:
        for isbn, book in library.items():
            status = "Available" if book['available'] else "Checked Out"
            print(f"{book['title']} by {book['author']} (ISBN: {isbn}) - {status}")
