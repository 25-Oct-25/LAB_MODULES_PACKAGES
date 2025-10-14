def add_book(library, title: str, author: str, isbn: str):
    
    # 

    if any(book["isbn"] == isbn for book in library):
        print("ISBN already exists. Please enter another one.")
        return

    book = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "available": True
    }

    library.append(book)
    print(f"'{title}' added successfully!")


def remove_book(library, isbn: str):
    for book in library:
        if book["isbn"] == isbn:
            library.remove(book)
            print("Book removed successfully.")
            return
    print("Book ISBN not found.")


def check_out_book(library, isbn: str):
    for book in library:
        if book["isbn"] == isbn:
            if book["available"]:
                book["available"] = False
                print("Book checked out successfully.")
            else:
                print("Book is already checked out.")
            return
    print("No book with that ISBN.")


def return_book(library, isbn: str):
    for book in library:
        if book["isbn"] == isbn:
            if not book["available"]:
                book["available"] = True
                print("Book returned successfully.")
            else:
                print("Book was not checked out.")
            return
    print("No book with that ISBN.")


def display_books(library):
    
    if not library:
        print("No books in the library.")
        return

    for book in library:
        status = "Available" if book["available"] else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {book['isbn']}) - {status}")