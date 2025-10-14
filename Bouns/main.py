from library import librarian

library = []

def main ():

    while True :

        print("""
            ====== library ======
            1. Add a book 
            2. Remove a book
            3. Check out a book
            4. Return a book 
            5. Display a book 
            6. Exit
        """)

        user_choeic = str(input("Enter what you want : ( Please enter a number )"))

        if user_choeic == "1":
            
            book_titel = str(input("Enter a title for your book : "))
            book_author = str(input("Enter an author for the book : "))
            book_isbn = str(input("Enter an ISBN for the book : "))
            
            librarian.add_book(library,book_titel,book_author,book_isbn)

        if user_choeic == "2":

            book_isbn = str(input("Enter an ISBN for the book : "))

            librarian.remove_book(library,book_isbn)
        
        if user_choeic == "3":

            book_isbn = str(input("Enter an ISBN for the book : "))            
            
            librarian.check_out_book(library,book_isbn)
        
        if user_choeic == "4":

            book_isbn = str(input("Enter an ISBN for the book : "))  

            librarian.return_book(library,book_isbn)
        
        if user_choeic == "5":
            
            librarian.display_books(library)
        
        if user_choeic == "6":
            
            break

main()