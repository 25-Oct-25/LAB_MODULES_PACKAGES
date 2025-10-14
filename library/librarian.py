
#Create add book function to the library dictionary
def add_book (library:dict, title:str, author:str , isbn:str ):
    new_book = {
        'title': title,
        'auther': author,
        'isbn': isbn,
        'available': True
    }
    library.append(new_book)

    if library['isbn'] == isbn:
        print('The book added successfuly to the library')

#Create remove book from library
def remove_book(library:dict, isbn:str):
    
    if library['isbn'] ==  isbn:
        library.pop('isbn')
        print(f'The book is removed successfuly from the library')
    
        

def check_out_book (library:dict, isbn:str):
    
    if library['isbn'] ==  isbn:
        library['available'] = False
        print(f'The book is out of the library')
    

def return_book (library:dict, isbn:str):

    if library['isbn'] ==  isbn:
        library['available'] = True
        print(f'The book is in of the library')

#Print a book list in the library
def display_books(library):

    for book in library:
        print(f' {book['title']} by {book['auther']} ( ISBN: {book['isbn']} - {book['available']}')
