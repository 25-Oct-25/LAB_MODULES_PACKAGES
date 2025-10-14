#import dateOP file
import dateOP
from library import librarian

#Calling a function that print the date of today
dateOP.todaydate()

library = {}

title_name = 'The Catcher in the Rye'
auther_name = 'J.D. Salinger'
isbn_number = '9780316769174'

librarian.add_book(library,title_name, auther_name,isbn_number)

title_name = 'To Kill a Mockingbird'
auther_name = 'Harper Lee'
isbn_number = '9780446310789'

librarian.add_book(library,title_name, auther_name,isbn_number)

title_name = '1984'
auther_name = 'George Orwell'
isbn_number = '9780451524935'

librarian.add_book(library,title_name, auther_name,isbn_number)

librarian.display_books(library)

librarian.check_out_book(library, '9780316769174')
