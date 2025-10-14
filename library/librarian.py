def add_book(library, title, author, isbn):
    book = {
        "title": title,
        "author": author,
        "isbn": isbn
    }
    library.append(book)

#calling data 
def add_book(library, title, author, isbn):
    # creat loob for 
    if isbn in library:
        print("Book with this ISBN already exists.")
    else:
        library[isbn] = {'title': title, 'author': author, 'available': True}
        print(f"Book '{title}' added successfully.")

def remove_book(library, isbn):
    if isbn in library:
        del library[isbn]
        print("Book removed successfully.")
    else:
        print("Book not found.")

def check_out_book(library, isbn):
    if isbn in library:
        if library[isbn]['available']:
            library[isbn]['available'] = False
            print("Book checked out successfully.")
        else:
            print("Book is already checked out.")
    else:
        print("Book not found.")

def return_book(library, isbn):
    if isbn in library:
        library[isbn]['available'] = True
        print("Book returned successfully.")
    else:
        print("Book not found.")

def display_books(library):
    for isbn, info in library.items():
        status = "Available" if info['available'] else "Checked Out"
        print(f"{info['title']} by {info['author']} (ISBN: {isbn}) - {status}")
