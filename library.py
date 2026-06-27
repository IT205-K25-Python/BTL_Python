from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, id, title, author, quantity):
        self.books.append(Book(id, title, author, quantity))

    def view_books(self):
        if not self.books:
            print("Không có sách nào trong thư viện")
            return
        for book in self.books:
            book.show_info()

    def search_book(self, id):
        for book in self.books:
            if book.id == id:
                return book
        return None

    def delete_book(self, id):
        book = self.search_book(id)
        if book is None:
            return False
        self.books.remove(book)
        return True

    def add_student(self, id, name, class_name):
        self.students.append(Student(id, name, class_name))

    def view_students(self):
        if not self.students:
            print("Không có sinh viên nào")
            return
        for student in self.students:
            student.show_info()

    def search_student(self, id):
        for student in self.students:
            if student.id == id:
                return student
        return None

    def delete_student(self, id):
        student = self.search_student(id)
        if student is None:
            return False
        self.students.remove(student)
        return True

    def borrow_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            raise ValueError("Book not found")
        if not book.borrow():
            raise ValueError("Sách đã hết, không thể mượn")
        return book

    def return_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            raise ValueError("Book not found")
        book.return_book()
        return book
