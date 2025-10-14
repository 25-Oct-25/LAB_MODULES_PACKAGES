


def add_book(library:str, title:str, author:str, isbn:str):

    if isbn in library:
        print(f"ISBN {isbn} already exists in the library. Cannot add duplicate.")
        return
    library[isbn] = {
        "title" : title,
        "author" : author,
        "isbn" : isbn,
        "available" : True
    }


def remove_book(library:str, isbn:str):
    if isbn not in library:
        print(f"ISBN {isbn} not found in library")
        return
    del library[isbn]


def check_out_book(library:str, isbn:str):
    if isbn not in library:
        print(f"No book found with ISBN {isbn}.")
    elif not library[isbn]["available"]:
        print(f"The book '{library[isbn]['title']}' is already checked out.")
    else:
        library[isbn]["available"] = False


def return_book(library:str, isbn:str):
    if isbn not in library:
        print(f"No book found with ISBN {isbn}.")
    else:
        library[isbn]["available"] = True


def display_books(library:str):
    for book in library.values():
        status = "Available" if book["available"] else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {book['isbn']}) - {status}")
    print()    