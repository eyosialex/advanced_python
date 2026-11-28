"""Member domain model tracking library members and their borrowed books."""


class Member:
    """Represent a registered library member."""

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        """Record a borrowed Book if not already in the member's borrowed list."""
        if book.isbn not in [b.isbn for b in self.borrowed_books]:
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book):
        """Remove a returned Book from the member's borrowed list."""
        for borrowed in self.borrowed_books:
            if borrowed.isbn == book.isbn:
                self.borrowed_books.remove(borrowed)
                return True
        return False

    def display(self):
        """Print member details and all currently borrowed books."""
        print(f"Member ID: {self.member_id}")
        print(f"Name: {self.name}")
        print("Borrowed Books:")
        if not self.borrowed_books:
            print("  None")
        else:
            for book in self.borrowed_books:
                print(f"  - {book.title} ({book.isbn})")
