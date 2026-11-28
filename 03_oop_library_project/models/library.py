"""Library collection model managing books and registered members."""


class Library:
    """In-memory catalog storing Book objects by ISBN and Member objects by ID."""

    def __init__(self):
        self.books = {}     # Dictionary mapping ISBN -> Book object
        self.members = {}   # Dictionary mapping member_id -> Member object

    def add_book(self, book):
        """Add a Book if its ISBN is not already registered."""
        if book.isbn not in self.books:
            self.books[book.isbn] = book
            return True
        return False

    def remove_book(self, isbn):
        """Remove a Book by ISBN if present."""
        if isbn in self.books:
            del self.books[isbn]
            return True
        return False

    def add_member(self, member):
        """Register a Member if their member_id is unique."""
        if member.member_id not in self.members:
            self.members[member.member_id] = member
            return True
        return False

    def get_book(self, isbn):
        """Look up and return a Book by ISBN (or None if missing)."""
        return self.books.get(isbn)

    def get_member(self, member_id):
        """Look up and return a Member by member_id (or None if missing)."""
        return self.members.get(member_id)

    def find_books_by_title(self, title):
        """Return all books whose title matches the query (case-insensitive)."""
        query = title.lower()
        return [book for book in self.books.values() if query in book.title.lower()]
