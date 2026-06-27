from library import Library


def add_book(library):
    id = input("Mã sách: ")
    title = input("Tên sách: ")
    author = input("Tác giả: ")
    try:
        quantity = int(input("Số lượng: "))
        if quantity < 0:
            raise ValueError("Số lượng không được âm")
        library.add_book(id, title, author, quantity)
        print("Thêm sách thành công")
    except ValueError as e:
        print(f"Lỗi: {e}")


def view_books(library):
    library.view_books()


def search_book(library):
    id = input("Nhập mã sách: ")
    book = library.search_book(id)
    if book:
        print("Đã tìm thấy sách")
        book.show_info()
    else:
        print("Book not found")


def delete_book(library):
    id = input("Nhập mã sách cần xóa: ")
    if library.delete_book(id):
        print("Xóa sách thành công")
    else:
        print("Book not found")


def add_student(library):
    id = input("Mã sinh viên: ")
    name = input("Họ tên: ")
    class_name = input("Lớp: ")
    library.add_student(id, name, class_name)
    print("Thêm sinh viên thành công")


def view_students(library):
    library.view_students()


def search_student(library):
    id = input("Nhập mã sinh viên: ")
    student = library.search_student(id)
    if student:
        print("Đã tìm thấy sinh viên")
        student.show_info()
    else:
        print("Không tìm thấy sinh viên")


def delete_student(library):
    id = input("Nhập mã sinh viên cần xóa: ")
    if library.delete_student(id):
        print("Xóa sinh viên thành công")
    else:
        print("Không tìm thấy sinh viên")


def borrow_book(library):
    id = input("Nhập mã sách cần mượn: ")
    try:
        library.borrow_book(id)
        print("Mượn sách thành công")
    except ValueError as e:
        print(f"Lỗi: {e}")


def return_book(library):
    id = input("Nhập mã sách cần trả: ")
    try:
        library.return_book(id)
        print("Trả sách thành công")
    except ValueError as e:
        print(f"Lỗi: {e}")


def show_menu():
    print("""
========== LIBRARY MANAGEMENT ==========
        1. Add Book
        2. View Books
        3. Search Book"
        4. Delete Book
        5. Add Student
        6. View Students
        7. Search Student
        8. Delete Student
        9. Borrow Book
        10. Return Book
        0. Exit
=========================================
        """)


def main():
    library = Library()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                add_book(library)
            case "2":
                view_books(library)
            case "3":
                search_book(library)
            case "4":
                delete_book(library)
            case "5":
                add_student(library)
            case "6":
                view_students(library)
            case "7":
                search_student(library)
            case "8":
                delete_student(library)
            case "9":
                borrow_book(library)
            case "10":
                return_book(library)
            case "0":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
