## Mini Project : Libraray Management System

library = []

def add_books():
    book = input("Enter Book Name to be added :")
    library.append(book)
    print(f"'{book}' has been added")

def issue_book():
    book = input("Enter book name to be issued :")
    if book in library:
        library.remove(book)
        print(f"'{book}'has been issued")
    else:
        print("Book not found")

def return_book():
    book = input("Enter book name to be returned:")
    library.append(book)
    print(f"'{book}' has been returned")

    
def view_books(book_list):
    if len(book_list) == 0:
        print("No books available")
    else:
        print("Book List:")
        for book in book_list:
            print(book)
    
           
while(True):
    print(" ===========Welcome to The Library Management Project============")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Book")
    print("5. Exit")


    choice = int(input("Enter your Choice:"))


    if choice == 1:
        add_books()

    elif choice == 2:
        issue_book()

    elif choice == 3:
        return_book()

    elif choice == 4:
        view_books(library)

    elif choice == 5:
        print("Thankyou,You are now Exiting Library System")
        break

    else:
        print("Invalid choice. Try again")