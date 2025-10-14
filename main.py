from library import librarian



def prompt_add(lib):
    title = input("Enter book title: ").strip()
    author = input("Enter author: ").strip()
    isbn = input("Enter ISBN: ").strip()
    librarian.add_book(lib, title, author, isbn)

def prompt_remove(lib):
    isbn = input("Enter ISBN to remove: ").strip()
    librarian.remove_book(lib, isbn)

def prompt_checkout(lib):
    isbn = input("Enter ISBN to check out: ").strip()
    librarian.check_out_book(lib, isbn)

def prompt_return(lib):
    isbn = input("Enter ISBN to return: ").strip()
    librarian.return_book(lib, isbn)

def menu():
    print("Library Menu")
    print("1. Add book")
    print("2. Remove book")
    print("3. Check out book")
    print("4. Return book")
    print("5. Display books")
    print("6. Exit")

def main():
    lib = {} 



    while True:
        menu()
        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            prompt_add(lib)
        elif choice == "2":
            prompt_remove(lib)
        elif choice == "3":
            prompt_checkout(lib)
        elif choice == "4":
            prompt_return(lib)
        elif choice == "5":
            librarian.display_books(lib)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
        print()  

if __name__ == "__main__":
    main()