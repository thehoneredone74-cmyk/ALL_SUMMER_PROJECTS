books = {}

def add_book():
    title = input("Enter the name of the book:-  ")
    author = input("Enter the name of the author:-  ")
    year = int(input("Enter the year of the publication:-  "))
    ISBNid = int(input("Enter the ISBN (unique id) of the book:-  "))

    if ISBNid in books:
        print("The book is already in the library!!")
    else:
        books[ISBNid] = {"Title": title, "Author": author, "Year": year,
                         "Status": "Available", "borrowed_by": None, "borrow_date": None}
        print("Book added!!")

def view_book():
    ISBNid = int(input("Enter the ISBN (ID) number of your book:-  "))
    if ISBNid not in books:
        print("Book with that id does not exist!!")
    else:
        data = books[ISBNid]
        print(f"== ALL DETAIL OF THE BOOK WITH THE ID {ISBNid} are:~> ")
        print(f"| Title  | ==> {data['Title']}")
        print(f"| Author | ==> {data['Author']}")
        print(f"| Year   | ==> {data['Year']}")
        print(f"| Status | ==> {data['Status']}")

def update_book():
    ISBNid = int(input("Enter the ISBN (ID) number of the book you want to update: "))
    if ISBNid not in books:
        print("Book not found!")
    else:
        update_what = input("Enter what you want to update (title/author/year): ").strip().lower()
        update_to = input(f"Enter a new value for {update_what}: ")
        
        if update_what == "year":
            books[ISBNid]["Year"] = update_to
        elif update_what == "author":
            books[ISBNid]["Author"] = update_to
        elif update_what == "title":
            books[ISBNid]["Title"] = update_to
        else:
            print("Invalid field!")
            return
        print("Book updated!")

def delete_book():
    ISBNid = int(input("Enter the ISBN (ID) number of the book you want to delete: "))
    if ISBNid not in books:
        print("Book not found!")
    else:
        books.pop(ISBNid)
        print("Book deleted!")

def search_by_title():
    result = []
    search_item = input("Enter your search item(title): ").strip().lower()
    for ISBNid, data in books.items():
        if search_item in data["Title"].lower():
            result.append(ISBNid)
    
    if result:
        print("All matching titles are listed below:- ")
        for id in result:
            print(f"  - {id}: {books[id]['Title']}")
    else:
        print("No match found!")

def search_by_author():
    result = []
    search_item = input("Enter the book's author: ").strip().lower()
    for ISBNid, data in books.items():
        if search_item in data["Author"].lower():
            result.append(ISBNid)
    
    if result:
        print("All matching authors are listed below:- ")
        for id in result:
            print(f"  - {id}: {books[id]['Author']}")
    else:
        print("No match found!")

def borrow_book():
    ISBNid = int(input("Enter the book id (ISBN) you want to borrow: "))
    if ISBNid not in books:
        print("Book not found!")
    elif books[ISBNid]["Status"] == "Borrowed":
        print("Already borrowed!")
    else:
        name = input("Enter the name of the borrower: ")
        date = input("Enter the borrowed date: ")
        books[ISBNid]["Status"] = "Borrowed"
        books[ISBNid]["borrowed_by"] = name
        books[ISBNid]["borrow_date"] = date
        print("Book borrowed!")

def return_book():
    ISBNid = int(input("Enter the book id (ISBN) you want to return: "))
    if ISBNid not in books:
        print("Book not found!")
    elif books[ISBNid]["Status"] == "Available":
        print("Already Available!")
    else:
        books[ISBNid]["Status"] = "Available"
        books[ISBNid]["borrowed_by"] = None
        books[ISBNid]["borrow_date"] = None
        print("Book returned! Thanks!!")

def list_available():
    result = []
    for ISBNid, data in books.items():
        if books[ISBNid]["Status"] == "Available":
            result.append(ISBNid)

    if result:
        print("All Available books are listed below:- ")
        for id in result:
            print(f"  - {id}: {books[id]['Title']}")
    else:
        print("No available books!")

def list_borrowed():
    result = []
    for ISBNid, data in books.items():
        if books[ISBNid]["Status"] == "Borrowed":
            result.append(ISBNid)

    if result:
        print("All borrowed books are listed below:- ")
        for id in result:
            print(f"  - {id}: {books[id]['Title']} | Borrowed by: {books[id]['borrowed_by']} | Date: {books[id]['borrow_date']}")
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
    choice = input("Enter your choice: ")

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