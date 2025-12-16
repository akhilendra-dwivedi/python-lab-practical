class Library:
    def __init__(self):   #constructor that will add a list for books
        self.books = []

    def add_book(self, book):
        self.books.append(book)   #add a new book
        print("Book added successfully")

    def remove_book(self, book):
        if book in self.books:    #book found in list
            self.books.remove(book)  #remove the book
            print("Book removed successfully")
        else:
            print("Book not found")

    def search_book(self, title):
        if title in self.books:  #search book name
            print("Book is available")
        else:
            print("Book not found")

    def display_books(self):
        if len(self.books) == 0:
            print("No books available")
        else:
            print("Available books:")
            for book in self.books:
                print(book)

lib = Library()   #instance of libarary class

lib.add_book("Python")
lib.add_book("ADMEP")
lib.add_book("ADML")

lib.display_books()
lib.search_book("Python")
lib.remove_book("Data Structures")
lib.display_books()
