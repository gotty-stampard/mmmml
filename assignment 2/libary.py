class Book:
    def __init__(self, title, semester):
        self.title = title
        self.semester = semester
        self.available = True

    def display(self):
        status = "Available" if self.available else "Issued"
        print(f"{self.title} | Semester: {self.semester} | {status}")


class Library:
    def __init__(self):
        self.books = [
            # First Semester
            Book("Engineering Mathematics I", 1),
            Book("Physics", 1),
            Book("Chemistry", 1),
            Book("Basic Electrical Engineering", 1),
            Book("Programming in C", 1),

            # Second Semester
            Book("Engineering Mathematics II", 2),
            Book("Object Oriented Programming", 2),
            Book("Digital Logic", 2),
            Book("Applied Mechanics", 2),
            Book("Engineering Drawing II", 2)
        ]

    def display_books(self):
        print("\n========== WRC CAMPUS LIBRARY ==========")
        for i, book in enumerate(self.books, start=1):
            print(f"{i}. ", end="")
            book.display()

    def issue_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    book.available = False
                    print(f"\n'{book.title}' has been issued.")
                else:
                    print("\nBook is already issued.")
                return
        print("\nBook not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    book.available = True
                    print(f"\n'{book.title}' has been returned.")
                else:
                    print("\nThis book was not issued.")
                return
        print("\nBook not found.")


library = Library()

while True:
    print("\n===== WRC Library Management System =====")
    print("1. Display Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.display_books()

    elif choice == "2":
        title = input("Enter book title to issue: ")
        library.issue_book(title)

    elif choice == "3":
        title = input("Enter book title to return: ")
        library.return_book(title)

    elif choice == "4":
        print("Thank you for using WRC Library Management System.")
        break

    else:
        print("Invalid choice. Please try again.")