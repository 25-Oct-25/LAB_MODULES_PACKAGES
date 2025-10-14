from Library import librarian

library={}
while True:
    menu = '''
    1- Add book
    2- Remove book
    3- Check out book
    4- Return book
    5- Display books
    6- Exist
    '''

    print(menu)
    service= int (input("What do you wish to do?\n"))

    if service== 1:
        title= input("Please enter the book title:\n")
        author= input("Please enter the author name:\n")
        isbn= input("Please enter the ISBN number:\n")

        librarian.add_book(library,title, author, isbn)   

    elif service== 2:
        isbn= input("Please enter the ISBN number:\n")
        librarian.remove_book(library,isbn)

    elif service== 3:
        isbn= input("Please enter the ISBN number:\n")
        librarian.check_out_book(library,isbn)

    elif service== 5:
        librarian.display_books(library)

    else:
        print("Thank you!")
        break
