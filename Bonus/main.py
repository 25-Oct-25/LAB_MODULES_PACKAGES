from library import librarian

def main():

    library={}

    menu='''
    Wellcome To The library
    1- Add a Book 📖.
    2- Remove a Book📕.
    3- Check Out Book.
    4- return a Book.
    5- Display Books in the Library📚
    6- Exit'''

    while True:
        print(menu)
        choice=int(input("Type your choice(1-6): "))
        if choice == 1:
            print("Add a new book to the library")
            title = input("Book Title: ")
            author = input("Book Author: ")
            isbn = input("ISBN of the Book: ")
            librarian.add_book(library, title, author, isbn)

        elif choice == 2:
            print("Remove a book from the library")
            isbn = input("ISBN of the Book to Remove it: ")
            librarian.remove_book(library, isbn)

        elif choice == 3:
            print("Check Out if The Book is Available")
            isbn = input("ISBN of the Book: ")
            librarian.check_out_book(library, isbn)

        elif choice == 4:
            print("Return a book to the library")
            isbn = input("ISBN of the Book to Return it: ")
            librarian.return_book(library,isbn)

        elif choice == 5:
            print("📚📚📚📚📚📚📚📚\n")
            librarian.display_books(library)

        elif choice == 6:
            print("Goodbye👋. Come everyday")
            break
        else:
            print("⚠️ Invalid choice. Please try again (1-6).")

if __name__=="__main__":
    main()