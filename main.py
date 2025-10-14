import dateOP
from library import librarian  # يُستخدم في جزء الـ BONUS

def run_basic_part():
    # يطبع تاريخ اليوم حسب المطلوب في القسم الأول
    dateOP.print_today()

def run_bonus_part():
    # ديمو بسيط لإدارة مكتبة بدون كلاسات
    lib = {}  # القاموس الذي سيحمل الكتب

    librarian.add_book(lib, "The Catcher in the Rye", "J.D. Salinger", "9780316769174")
    librarian.add_book(lib, "To Kill a Mockingbird", "Harper Lee", "9780446310789")
    librarian.add_book(lib, "1984", "George Orwell", "9780451524935")

    librarian.display_books(lib)
    librarian.check_out_book(lib, "9780316769174")
    librarian.display_books(lib)
    librarian.return_book(lib, "9780316769174")
    librarian.display_books(lib)
    librarian.remove_book(lib, "9780446310789")
    librarian.display_books(lib)

if __name__ == "__main__":
    run_basic_part()
    print("-" * 40)
    run_bonus_part()
