

from library import librarian

library = {}
librarian.add_book(library, "1984", "Geoge Orwell", "9780451524935")
librarian.add_book(library, "To Kill a Mocingbird", "Harper Lee", "9780446310789")

librarian.display_books(library)
librarian.check_out_book(library, "9780451524935")
librarian.return_book(library, "9780451524935")
librarian.display_books(library)