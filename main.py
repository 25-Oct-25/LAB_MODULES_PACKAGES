from library import librarian

# empty list
my_library = {}

# add the book (dicitionary)
librarian.add_book(my_library, "The Catcher in the Rye", "J.D. Salinger", "9780316769174")
librarian.add_book(my_library, "To Kill a Mockingbird", "Harper Lee", "9780446310789")
librarian.add_book(my_library, "1984", "George Orwell", "9780451524935")

# show the book
print("\n--- Library Books ---")
librarian.display_books(my_library)


librarian.check_out_book(my_library, "9780316769174")


print("\n--- After Checkout ---")
librarian.display_books(my_library)

# return book
librarian.return_book(my_library, "9780316769174")

# show that after return
print("\n--- After Return ---")
librarian.display_books(my_library)

from library import librarian

my_library = []
librarian.add_book(my_library, "The Catcher in the Rye", "J.D. Salinger", "9780316769174")

print(my_library)

