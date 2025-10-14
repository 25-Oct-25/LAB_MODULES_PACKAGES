

def add_book(library, title: str, author: str, isbn: str):

    if isbn in library:
        print("The book already exists")
    else: 
        new_book = {
            "title" : title,
            "author" : author,
            "isbn" : isbn,
            "available" : True
        }
        library[isbn] = new_book


def remove_book(library, isbn):
    if isbn in library:
        library.pop(isbn)
    else:
        print(f"Book with {isbn} does not exist")


def check_out_book(library, isbn):
    if isbn in library:
        if library[isbn]['available']:
            library[isbn]['available'] = False
        else:
            print(f"{isbn} This book is not available")


def return_book(library, isbn):
        if not library[isbn]['available']:
            library[isbn]['available'] = True
        else:
            print(f"{isbn} This book is not available")

def display_books(library):
    for isbn, book in library.items():
        status = "Available" if book.get('available', False) else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {isbn}) - {status}")