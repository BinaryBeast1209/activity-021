class MyLibraryBookOrganiser:
    def __init__(self):
        self.books = []
        self.librarian_details = {}

    def add_book(self, book_name):
        self.books.append(book_name)
        print(f'Book {book_name} added successfully.\n')

    def remove_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f'Book {book_name} removed successfully.\n')
        else:
            print(f'Book {book_name} not found in the library.\n')

    def sort_books(self):
        self.books.sort()
        print('Books sorted successfully.\n')

    def reverse_books(self):
        self.books.reverse()
        print('Books reversed successfully.\n')

    def get_book_at_index(self, index):
        try:
            return self.books[index]
        except IndexError:
            print('Invalid index.\n')

    def get_books_in_range(self, start, end):
        return self.books[start:end]

    def add_librarian_details(self, name, email, phone):
        self.librarian_details['name'] = name
        self.librarian_details['email'] = email
        self.librarian_details['phone'] = phone
        print('Librarian details added successfully.\n')

    def update_librarian_details(self, key, value):
        if key in self.librarian_details:
            self.librarian_details[key] = value
            print('Librarian details updated successfully.\n')
        else:
            print('Invalid key.\n')

    def create_book_directory(self, authors):
        return dict(zip(self.books, authors))

# Example usage
organiser = MyLibraryBookOrganiser()
organiser.add_book('Book1')
organiser.add_book('Book2')
organiser.add_librarian_details('John Doe', 'john@example.com', '1234567890')
print(organiser.create_book_directory(['Author1', 'Author2']))