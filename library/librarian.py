

def add_book(library, title, author, isbn) :
    '''
    check id isbn already exist ot not
    if not it will add the book (title,auther , isbn , avalible set to true) to decchenry
    '''
    if isbn in library:
        print(f"A book with ISBN {isbn} already exist") 
    else:
        available=True
        library[isbn]={
        "title":title ,
        "author":author ,
        "isbn":isbn ,
        "available":available}
        print(f"Book: {title} ISBN: {isbn} added successfully")



def remove_book(library, isbn):
    '''
    check if isbn exist then will remove the data of isbn
    '''
    if isbn not in library:
        print(f"The book with ISBN : {isbn} not exist")
    else:
        library.pop(isbn)
        print("Removed book successfully :")


def check_out_book(library, isbn):
    '''
    first check if isbn exist 
    seconed check from avalible if availble it will checked out and set avalible to false
    
    '''
    if isbn in library:
        if library[isbn]["available"] == False:
            print("The book is already check out !")
        else:
            library[isbn]["available"]=False
            print(f"The book with ISBN : {isbn} check out seccessfully")
    else:
        print(f"The book with ISBN: {isbn} not found")


def return_book(library, isbn):
    '''
    first check if isbn exist 
    seconed check if avalible or not
    if not it will returned book and set avalible to true
    '''
    if isbn in library:
        if library[isbn]["available"] == False:
            library[isbn]["available"]=True
            print("The book with ISBN: {isbn} returned seccessfully ")
        else:
            print(f"The book with ISBN: {isbn} is already returned !")
    else:
        print(f"The book with ISBN: {isbn} not found !")


def display_books(library):
    '''
    check the library is empty or not
    if not it will print all data in library
    '''
    if not library:
        print("The library is empty.")
        return
    print("\nBooks in the Library:")
    print("-" * 40)
    for isbn, book in library.items():
        status = "Available" if book['available'] else "Checked Out"
        print(f"{book['title']} by {book['author']} (ISBN: {isbn}) - {status}")
    print("-" * 40)
         




