
def add_book(library:dict, title:str, author:str, isbn:str):
    if isbn in library:
        print("Book already exists in the library.")
    else:
        library[isbn] = {
            "title" : title,
            "author" : author,
            "available": True 
        }
        print(f"Book '{title}' added successfully!")



def remove_book(library:dict, isbn:str):
    if isbn in library:
        del library[isbn]
        print(f"Book with ISBN {isbn} has been removed.")

    else:
        print(f"Book with ISBN {isbn} not found in the library.")


def check_out_book(library:dict, isbn:str):
    if isbn in library:
        if library[isbn]["available"]:
            library[isbn]["avaliable"] = False
            print(f"Book '{library[isbn]['title']}' has been checed out.")
        else:
            print("Book is already checked out.")
    else:
        print("Book not found in the library.")


def return_book(library:dict, isbn:str):
    if isbn in library:
        library[isbn]["available"] = True
        print(f"Book '{library[isbn]['title']}' has been returned.")
    else:
        print("Book not found in the library.")



def display_books(library:dict):
            if library:
                for isbn, info in library.items():
                    status = "Available" if info["available"] else "checked out"
                    print(f"{info['title']} by {info['author']} (ISBN: {isbn}) - {status}")
                else:
                    print("Library is empty.")
