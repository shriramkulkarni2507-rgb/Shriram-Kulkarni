# Project 3: Library Management System — 12 Slides

## Slide 1 — Introduction
A Library Management System is a simple Python program that helps a librarian manage books. It can add books, search for books, issue books to readers, and record returned books.

## Slide 2 — What Is a Library Management System?
It is a computer-based system for keeping basic library book records. In this beginner version, the records are stored while the program is running.

## Slide 3 — Objectives
- Keep book details organised.
- Make it easier to find a book.
- Record when a book is issued.
- Record when a book is returned.
- Show which books are available.

## Slide 4 — Main Features
1. Add a new book.
2. View all books.
3. Search by book ID or title.
4. Issue an available book.
5. Return an issued book.

## Slide 5 — Tools and Technologies
- Python 3
- PyCharm or another Python editor
- Keyboard and terminal for input/output

No external library is required.

## Slide 6 — Book Information
Each book has:
- Book ID: a unique identifier, such as B101.
- Title: the book's name.
- Author: the writer's name.
- Availability: whether the book is available or issued.

The program stores each book in a Python dictionary.

## Slide 7 — Working Flow
1. Start the program.
2. Display the menu.
3. Read the user's choice.
4. Run the selected operation.
5. Return to the menu until the user chooses Exit.

## Slide 8 — Python Concepts Used
- Variables store values.
- Dictionaries store book records.
- Functions organise tasks.
- if/elif/else selects an operation.
- while loops keep the menu running.
- for loops display and search records.
- string methods help search without case sensitivity.

## Slide 9 — Code: Store and Add Books
We create an empty dictionary named `books`. The `add_book()` function asks for an ID, title, and author. It checks that the ID is not already used before storing the book.

```python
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
```

## Slide 10 — Code: Search, Issue, and Return
Search checks the ID or title. Issue changes availability to False. Return changes it back to True.

```python
def search_book():
    keyword = input("Enter book ID or title: ").strip().lower()
    found = False
    for book_id, book in books.items():
        if (keyword == book_id.lower()
                or keyword in book["title"].lower()):
            status = "Available" if book["available"] else "Issued"
            print(book_id, book["title"], "-", book["author"], "-", status)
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
```

## Slide 11 — Output and Testing
Example:
- Add B101, "Wings of Fire", by "A. P. J. Abdul Kalam".
- Search for "Wings".
- Issue B101: status becomes Issued.
- Return B101: status becomes Available.

Test an unknown ID and try issuing the same book twice. The program should show helpful messages.

## Slide 12 — Conclusion and Future Improvements
This project demonstrates how Python can manage simple book records. Future improvements could include saving records in a file or database, member accounts, due dates, and late-fee calculations.

**Learning reminder:** Run the program yourself, test each menu option, and make small changes so you can explain how every function works.
