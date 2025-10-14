def add_book(library:dict, title:str, author:str, isbn:str):

    if isbn in library:
        print("The book alresdy exist.")
        return

    new_book={
        "title": title,
        "author": author,
        "ISBN": isbn,
        "available": True

    }

    library[isbn]= new_book
    print(f"The book {title} is added successfuly.")

def remove_book(library, isbn):

    if isbn in library:
        del [isbn]
        print(f"Book deleted successfuly.")
    else:
        print(f"Sorry book with ISBN {isbn} doesn't exist.")

def check_out_book(library, isbn):

    if isbn not in library:
        print(f"Sorry, The book with ISBN {isbn} doesn't exist.")

    elif not  library[isbn]["available"]:
        print(f"Sorry, The book with ISBN {isbn} is already checked out.")

    else:
        library[isbn]["available"]= False
        print(f"Book with ISBN {isbn} is successfuly checked out.")


def return_book(library, isbn):

    if isbn not in library:
        print(f"Sorry, The book with ISBN {isbn} doesn't exist.")

    else:
        library[isbn]["available"]= True
        print(f"Book with ISBN {isbn} is successfuly returned.")

def display_books(library):
    
    if not library:
        print("The library is empty.")
        return

    for book in library.values():

        if not ["available"]:
            status="Checked Out"
        else:
            status= "Available"
        print(f"{book["title"]} by {book["author"]} (ISBN: {book["ISBN"]} - {status})")