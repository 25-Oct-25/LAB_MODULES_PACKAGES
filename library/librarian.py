
def add_book(library, title, author, isbn):
 
    if isbn in library:
      print("already exists in the library")

    else:
      library[isbn]= {"title": title,
                      "author": author,
                      "isbn": isbn,
                      "available": True
      }
      print(f"Book {title} added successfully")

        
def remove_book(library, isbn):
    if isbn in library:
        library.pop(isbn)
    else:
        print("The book not exists")


def check_out_book(library, isbn):
    if isbn in library:
        if library[isbn]["available"]:
            library[isbn]["available"] = False
            print(f"Book {library[isbn]['title']} - checked out")
        else:
            print(f"Book {library[isbn]['title']} - is already checked out")
    else:
        print(f"No book found with ISBN {isbn}")

    

def return_book(library, isbn):
    if isbn in library:
        library[isbn]["available"] = True
        print(f"Book {library[isbn]['title']} - has been returned")
    else:
        print(f"No book found with ISBN {isbn}")


def display_books(library):
    if not library:
        print("No books available in the library")
    else:
        for book in library.values():
            if book["available"]:
                status = "Available"
            else:
                status = "Checked Out"
                
            print(f"{book['title']} by {book['author']} (ISBN: {book['isbn']}) - {status}")








