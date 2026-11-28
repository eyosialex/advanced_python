"""Book domain model demonstrating class, instance, classmethod, and staticmethod."""


class Book:
    """Represent a physical book in the library inventory."""

    # Class attribute tracking the count of currently available Book instances
    totalbook = 0

    def __init__(self, author, title, page, isbn=None):
        self.author = author
        self.title = title
        self.page = page
        self.isbn = isbn
        self.available = True
        Book.totalbook += 1

    def display(self):
        """Print formatted details about this book."""
        print(f"ISBN: {self.isbn}")
        print(f"Author: {self.author}")
        print(f"Title: {self.title}")
        print(f"Pages: {self.page}")
        print(f"Status: {'Available' if self.available else 'Borrowed'}")

    def is_big(self):
        """Return True if the book has more than 500 pages."""
        return self.page > 500

    def borrow(self):
        """Mark the book as borrowed if available; return True on success."""
        if self.available:
            self.available = False
            Book.totalbook -= 1
            print(f"Success: '{self.title}' has been borrowed.")
            return True
        print(f"Error: '{self.title}' is already borrowed.")
        return False

    def return_book(self):
        """Mark the book as returned if currently borrowed; return True on success."""
        if not self.available:
            self.available = True
            Book.totalbook += 1
            print(f"Success: '{self.title}' has been returned.")
            return True
        print(f"Info: '{self.title}' was not borrowed.")
        return False

    @classmethod
    def get_total_books(cls):
        """Print and return the total number of available books across instances."""
        print(f"Total available books: {cls.totalbook}")
        return cls.totalbook

    @staticmethod
    def check_page(page):
        """Classify a page count as 'large' (> 500) or 'medium'."""
        if page > 500:
            print("large")
        else:
            print("medium")
