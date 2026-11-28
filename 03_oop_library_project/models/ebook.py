"""Ebook subclass extending Book with digital file size metadata."""

from models.book import Book


class Ebook(Book):
    """Digital book inheriting core Book behavior and adding file_size."""

    def __init__(self, author, title, pages, file_size, isbn=None):
        super().__init__(author, title, pages, isbn=isbn)
        self.file_size = file_size

    def display(self):
        """Print Book details along with the digital file size."""
        super().display()
        print(f"File Size: {self.file_size}")
