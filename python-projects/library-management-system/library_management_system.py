# Project 3: Library Management System
# Beginner-friendly version: records stay in memory while the program runs.

books = {}


def add_book():
    book_id = input("Enter book ID: ").strip()

    if book_id in books:
        print("That book ID already exists.")
        return

    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()

    if not book_id or not title or not author:
        print("Please enter all book details.")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "available": True
    }
    print("Book added successfully.")


def view_books():
    if not books:
        print("No books have been added yet.")
        return

    print("\n--- LIBRARY BOOKS ---")
    for book_id, book in books.items():
        status = "Available" if book["available"] else "Issued"
        print(
            "ID:", book_id,
            "| Title:", book["title"],
            "| Author:", book["author"],
            "| Status:", status
        )


def search_book():
    keyword = input("Enter book ID or title: ").strip().lower()
    found = False

    for book_id, book in books.items():
        if (keyword == book_id.lower()
                or keyword in book["title"].lower()):
            status = "Available" if book["available"] else "Issued"
            print(
                book_id, "|", book["title"],
                "|", book["author"], "|", status
            )
            found = True

    if not found:
        print("No matching book found.")


def issue_book():
    book_id = input("Enter book ID to issue: ").strip()

    if book_id not in books:
        print("Book not found.")
    elif not books[book_id]["available"]:
        print("This book is already issued.")
    else:
        books[book_id]["available"] = False
        print("Book issued successfully.")


def return_book():
    book_id = input("Enter book ID to return: ").strip()

    if book_id not in books:
        print("Book not found.")
    elif books[book_id]["available"]:
        print("This book was not issued.")
    else:
        books[book_id]["available"] = True
        print("Book returned successfully.")


def main():
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Thank you for using the Library Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
