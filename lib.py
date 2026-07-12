"""
Library Management System (Interactive)
An OOP-based console application that takes live input from the user
through a menu-driven interface.
"""

from datetime import datetime, timedelta


class Book:
    def __init__(self, isbn, title, author, copies=1):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = copies
        self.available_copies = copies

    def is_available(self):
        return self.available_copies > 0

    def __str__(self):
        return f"[{self.isbn}] {self.title} by {self.author} " \
               f"({self.available_copies}/{self.total_copies} available)"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = {}  # isbn -> due_date

    def __str__(self):
        return f"Member[{self.member_id}] {self.name} - {len(self.borrowed_books)} book(s) borrowed"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}      # isbn -> Book
        self.members = {}    # member_id -> Member
        self.loan_days = 14

    # ---------- Book management ----------
    def add_book(self, isbn, title, author, copies=1):
        if isbn in self.books:
            self.books[isbn].total_copies += copies
            self.books[isbn].available_copies += copies
        else:
            self.books[isbn] = Book(isbn, title, author, copies)
        print(f"Added: {self.books[isbn]}")

    def remove_book(self, isbn):
        if isbn in self.books:
            removed = self.books.pop(isbn)
            print(f"Removed: {removed}")
        else:
            print("Book not found.")

    def search_book(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.books.values()
                if keyword in b.title.lower() or keyword in b.author.lower()]

    # ---------- Member management ----------
    def register_member(self, member_id, name):
        if member_id in self.members:
            print("Member already exists.")
            return
        self.members[member_id] = Member(member_id, name)
        print(f"Registered: {self.members[member_id]}")

    # ---------- Borrowing system ----------
    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if not member:
            print("Member not found.")
            return
        if not book:
            print("Book not found.")
            return
        if not book.is_available():
            print(f"'{book.title}' is currently unavailable.")
            return
        if isbn in member.borrowed_books:
            print(f"{member.name} has already borrowed this book.")
            return

        book.available_copies -= 1
        due_date = datetime.now() + timedelta(days=self.loan_days)
        member.borrowed_books[isbn] = due_date
        print(f"{member.name} borrowed '{book.title}'. Due on {due_date.strftime('%Y-%m-%d')}.")

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        if not member or isbn not in member.borrowed_books:
            print("No record of this member borrowing that book.")
            return

        book = self.books.get(isbn)
        due_date = member.borrowed_books.pop(isbn)
        book.available_copies += 1

        overdue_days = (datetime.now() - due_date).days
        if overdue_days > 0:
            print(f"{member.name} returned '{book.title}' {overdue_days} day(s) late.")
        else:
            print(f"{member.name} returned '{book.title}' on time.")

    # ---------- Reporting ----------
    def list_books(self):
        if not self.books:
            print("No books in the library.")
            return
        for book in self.books.values():
            print(book)

    def list_members(self):
        if not self.members:
            print("No members registered.")
            return
        for member in self.members.values():
            print(member)


# ---------------- Interactive Menu ----------------
def print_menu():
    print("""
========= City Library Menu =========
1.  Add a book
2.  Remove a book
3.  Search for a book
4.  Register a member
5.  Borrow a book
6.  Return a book
7.  List all books
8.  List all members
0.  Exit
=======================================""")


def main():
    library = Library("City Library")

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            isbn = input("Enter ISBN: ").strip()
            title = input("Enter title: ").strip()
            author = input("Enter author: ").strip()
            copies_input = input("Enter number of copies (default 1): ").strip()
            copies = int(copies_input) if copies_input.isdigit() else 1
            library.add_book(isbn, title, author, copies)

        elif choice == "2":
            isbn = input("Enter ISBN of the book to remove: ").strip()
            library.remove_book(isbn)

        elif choice == "3":
            keyword = input("Enter title or author keyword to search: ").strip()
            results = library.search_book(keyword)
            if results:
                print(f"\nFound {len(results)} result(s):")
                for book in results:
                    print(book)
            else:
                print("No matching books found.")

        elif choice == "4":
            member_id = input("Enter member ID: ").strip()
            name = input("Enter member name: ").strip()
            library.register_member(member_id, name)

        elif choice == "5":
            member_id = input("Enter member ID: ").strip()
            isbn = input("Enter ISBN of the book to borrow: ").strip()
            library.borrow_book(member_id, isbn)

        elif choice == "6":
            member_id = input("Enter member ID: ").strip()
            isbn = input("Enter ISBN of the book to return: ").strip()
            library.return_book(member_id, isbn)

        elif choice == "7":
            print("\n--- All Books ---")
            library.list_books()

        elif choice == "8":
            print("\n--- All Members ---")
            library.list_members()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()