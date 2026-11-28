"""Interactive CLI entry point for the OOP Library Management System."""

from importlib import util as importlib_util
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_DIR.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from models.bank_account import BankAccount
from models.book import Book
from models.ebook import Ebook
from models.student import Student
from services.library_service import LibraryService
from utils.helpers import print_section, prompt_positive_int


def _load_module(module_name: str, file_path: Path):
    """Dynamically load a Python file by path (useful for numbered lesson directories)."""
    spec = importlib_util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {module_name} from {file_path}")
    module = importlib_util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_lesson1_demo():
    """Demonstrate OOP concepts (Inheritance, Composition, Abstraction) and models."""
    oop_dir = REPO_ROOT / "02_object_oriented_programming"
    inheritance_mod = _load_module("oop_inheritance", oop_dir / "03_inheritance.py")
    composition_mod = _load_module("oop_composition", oop_dir / "04_composition.py")
    abstraction_mod = _load_module("oop_abstraction", oop_dir / "05_abstraction.py")

    Animal = inheritance_mod.Animal
    Dog = inheritance_mod.Dog
    Car = composition_mod.Car
    Engine = composition_mod.Engine
    DogAbstract = abstraction_mod.DogAbstract
    CatAbstract = abstraction_mod.CatAbstract

    print("\n--- OOP Lessons: Abstraction, Inheritance, Composition ---")
    my_animal = Animal("walk", "grunt")
    my_animal.display()
    dog2 = Dog("run", "bark", "Bulldog")
    dog2.display()
    engine1 = Engine("V8", "Gasoline")
    car = Car(engine1, "Eyosi")
    car.display()
    DogAbstract().sound()
    CatAbstract().sound()

    print("\n--- Models: Book, Ebook, Student, Bank Account ---")
    book1 = Book("eyosi", "fm addis", 250)
    book2 = Book("efrem", "agri", 300)
    student1 = Student("eyosi", 23, "software", 3.4)
    book1.display()
    book2.display()
    student1.display()
    print("Honors student?", student1.is_honors())

    account = BankAccount("Eyosi", 5000)
    account.deposit(1000)
    print("Balance:", account.get_balance())

    ebook = Ebook("Eric Matthes", "Python Crash Course", 544, "25 MB")
    ebook.display()


def main():
    """Run the interactive Library Management System CLI menu."""
    service = LibraryService()

    # Pre-populate the library with sample data
    service.add_new_book("J.K. Rowling", "Harry Potter and the Sorcerer's Stone", 309, "ISBN001")
    service.add_new_book("J.R.R. Tolkien", "The Hobbit", 310, "ISBN002")
    service.register_new_member("Alice")

    while True:
        print_section("Extensive Library Management System")
        print("1. Add a Book")
        print("2. Register a Member")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. List Available Books")
        print("6. View Member Details")
        print("7. Run OOP Lesson Demonstrations")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            title = input("Enter book title: ").strip()
            author = input("Enter author: ").strip()
            pages = prompt_positive_int("Enter number of pages: ")
            isbn = input("Enter ISBN: ").strip()
            service.add_new_book(author, title, pages, isbn)

        elif choice == "2":
            name = input("Enter member name: ").strip()
            service.register_new_member(name)

        elif choice == "3":
            member_id = input("Enter Member ID: ").strip()
            isbn = input("Enter Book ISBN: ").strip()
            service.borrow_book(member_id, isbn)

        elif choice == "4":
            member_id = input("Enter Member ID: ").strip()
            isbn = input("Enter Book ISBN: ").strip()
            service.return_book(member_id, isbn)

        elif choice == "5":
            service.list_available_books()

        elif choice == "6":
            member_id = input("Enter Member ID: ").strip()
            service.list_member_borrowed_books(member_id)

        elif choice == "7":
            run_lesson1_demo()

        elif choice == "8":
            print("Exiting Library Management System. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
