
from library import librarian



library={}
librarian.add_book(library,"The Catcher in the Rye","J.D. Salinger","9780316769174")
librarian.add_book(library,"To Kill a Mockingbird","Harper Lee","9780446310789")
librarian.add_book(library,"1984","George Orwell","9780451524935")


menu="""
Choose an option : 
1. Display All books
2. Add new book
3. Remove a book
4. Check out a book
5. Return a book
6. Exit
Enter Your choice : """
while True:
    choice=int(input(menu))
    if choice == 1 :
        librarian.display_books(library)
    elif choice == 2 :
        title1=input("Please Enter the title of the book : ")
        author=input("Please Enter the Author of the book : ")
        isbn=input("Please Enter the ISBN of the book : ")
        librarian.add_book(library,title1,author,isbn)
    elif choice == 3:
        isbn=input("Please Enter the ISBN of the book you want to remove : ")
        librarian.remove_book(library,isbn)
    elif choice == 4:
        isbn=input("Please Enter the ISBN of the book you want to check out : ")
        librarian.check_out_book(library,isbn)
    elif choice == 5:
        isbn=input("Please Enter the ISBN of the book you want to return : ")
        librarian.return_book(library,isbn)
    elif choice == 6 :
        break
    else:
        print("Invalid choice , please try again")


    


