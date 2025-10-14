

from library.librarian import add_book, remove_book, check_out_book, return_book, display_books

def main():
    library = {}
    
    # Adding books
    add_book(library, "The Catcher in the Rye", "J.D. Salinger", "9780316769174")
    add_book(library, "To Kill a Mockingbird", "Harper Lee", "9780446310789")
    add_book(library, "1984", "George Orwell", "9780451524935")
    
    # Displaying books
    print("Books in library:")
    display_books(library)
    print()

    # Checking out a book
    check_out_book(library, "9780316769174")
    
    # Displaying books after checkout
    print("Books in library after checkout:")
    display_books(library)
    print()

    # Returning a book
    return_book(library, "9780316769174")
    
    # Displaying books after return
    print("Books in library after return:")
    display_books(library)

if __name__ == "__main__":
    main()