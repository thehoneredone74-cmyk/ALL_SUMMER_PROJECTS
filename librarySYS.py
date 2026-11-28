
books = {}


def get_int(prompt):
    """Safely get an integer from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_non_empty(prompt):
    """Get text that is not empty or only spaces."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_isbn(prompt):
    """Get an ISBN as a string."""
    return get_non_empty(prompt)


def add_book():
    title = get_non_empty("Enter the name of the book: ")
    author = get_non_empty("Enter the name of the author: ")
    year = get_int("Enter the year of publication: ")
    ISBNid = get_isbn("Enter the ISBN (unique ID): ")

    if ISBNid in books:
        print("The book is already in the library!")
    else:
        books[ISBNid] = {
            "Title": title,
            "Author": author,
            "Year": year,
            "Status": "Available",
            "borrowed_by": None,
            "borrow_date": None
        }
        print("Book added!")


def view_book():
    ISBNid = get_isbn("Enter the ISBN of the book: ")

    if ISBNid not in books:
        print("Book with that ID does not exist!")
    else:
        data = books[ISBNid]
        print(f"\nDetails of book with ISBN {ISBNid}:")
        print(f"Title  : {data['Title']}")
        print(f"Author : {data['Author']}")
        print(f"Year   : {data['Year']}")
        print(f"Status : {data['Status']}")


def update_book():
    ISBNid = get_isbn("Enter the ISBN of the book to update: ")

    if ISBNid not in books:
        print("Book not found!")
        return

    update_what = input(
        "What do you want to update (title/author/year)? "
    ).strip().lower()

    if update_what not in ("title", "author", "year"):
        print("Invalid field!")
        return

    update_to = input(f"Enter the new {update_what}: ").strip()

    if not update_to:
        print("The new value cannot be empty!")
        return

    if update_what == "year":
        try:
            update_to = int(update_to)
        except ValueError:
            print("Invalid year. Please enter a whole number.")
            return

    field_names = {
        "title": "Title",
        "author": "Author",
        "year": "Year"
    }

    books[ISBNid][field_names[update_what]] = update_to
    print("Book updated!")


def delete_book():
    ISBNid = get_isbn("Enter the ISBN of the book to delete: ")

    if ISBNid not in books:
        print("Book not found!")
    else:
        books.pop(ISBNid)
        print("Book deleted!")


def search_by_title():
    search_item = input("Enter the title to search for: ").strip().lower()

    if not search_item:
        print("Search cannot be empty!")
        return

    result = []

    for ISBNid, data in books.items():
        if search_item in data["Title"].lower():
            result.append(ISBNid)

    if result:
        print("Matching books:")
        for ISBNid in result:
            print(f"  - {ISBNid}: {books[ISBNid]['Title']}")
    else:
        print("No match found!")


def search_by_author():
    search_item = input("Enter the author's name to search for: ").strip().lower()

    if not search_item:
        print("Search cannot be empty!")
        return

    result = []

    for ISBNid, data in books.items():
        if search_item in data["Author"].lower():
            result.append(ISBNid)

    if result:
        print("Matching authors:")
        for ISBNid in result:
            print(f"  - {ISBNid}: {books[ISBNid]['Author']}")
    else:
        print("No match found!")


def borrow_book():
    ISBNid = get_isbn("Enter the ISBN of the book to borrow: ")

    if ISBNid not in books:
        print("Book not found!")
    elif books[ISBNid]["Status"] == "Borrowed":
        print("The book is already borrowed!")
    else:
        name = get_non_empty("Enter the name of the borrower: ")
        date = get_non_empty("Enter the borrowed date: ")

        books[ISBNid]["Status"] = "Borrowed"
        books[ISBNid]["borrowed_by"] = name
        books[ISBNid]["borrow_date"] = date

        print("Book borrowed!")


def return_book():
    ISBNid = get_isbn("Enter the ISBN of the book to return: ")

    if ISBNid not in books:
        print("Book not found!")
    elif books[ISBNid]["Status"] == "Available":
        print("The book is already available!")
    else:
        books[ISBNid]["Status"] = "Available"
        books[ISBNid]["borrowed_by"] = None
        books[ISBNid]["borrow_date"] = None

        print("Book returned! Thank you!")


def list_available():
    available = [
        ISBNid for ISBNid, data in books.items()
        if data["Status"] == "Available"
    ]

    if available:
        print("Available books:")
        for ISBNid in available:
            print(f"  - {ISBNid}: {books[ISBNid]['Title']}")
    else:
        print("No available books!")


def list_borrowed():
    borrowed = [
        ISBNid for ISBNid, data in books.items()
        if data["Status"] == "Borrowed"
    ]

    if borrowed:
        print("Borrowed books:")
        for ISBNid in borrowed:
            data = books[ISBNid]
            print(
                f"  - {ISBNid}: {data['Title']} | "
                f"Borrowed by: {data['borrowed_by']} | "
                f"Date: {data['borrow_date']}"
            )
    else:
        print("No borrowed books!")


def menu():
    print("\n=== LIBRARY MANAGEMENT SYSTEM ===")
    print("1. Add book")
    print("2. View book")
    print("3. Update book")
    print("4. Delete book")
    print("5. Search by title")
    print("6. Search by author")
    print("7. Borrow book")
    print("8. Return book")
    print("9. List available books")
    print("10. List borrowed books")
    print("11. Exit")


while True:
    menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_book()
    elif choice == "2":
        view_book()
    elif choice == "3":
        update_book()
    elif choice == "4":
        delete_book()
    elif choice == "5":
        search_by_title()
    elif choice == "6":
        search_by_author()
    elif choice == "7":
        borrow_book()
    elif choice == "8":
        return_book()
    elif choice == "9":
        list_available()
    elif choice == "10":
        list_borrowed()
    elif choice == "11":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
