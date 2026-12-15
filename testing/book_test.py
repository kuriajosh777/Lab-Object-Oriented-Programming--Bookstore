import pytest

from lib.book import Book


class TestBook:
    """Tests for the Book class in lib/book.py"""

    def test_is_class(self):
        """is a class with the name 'Book'"""
        assert isinstance(Book("Dune", 412), Book)

    def test_title_and_page_count_set(self):
        """stores the title and page_count passed in"""
        book = Book("Dune", 412)
        assert book.title == "Dune"
        assert book.page_count == 412

    def test_requires_title_and_page_count(self):
        """raises TypeError if title or page_count is missing"""
        with pytest.raises(TypeError):
            Book()
        with pytest.raises(TypeError):
            Book("Dune")

    def test_page_count_is_integer(self):
        """accepts integers for page_count"""
        book = Book("Dune", 412)
        book.page_count = 500
        assert book.page_count == 500

    def test_page_count_not_integer_prints_message(self, capsys):
        """prints a message and keeps the old value for a non-integer"""
        book = Book("Dune", 412)
        book.page_count = "many"
        assert capsys.readouterr().out == "page_count must be an integer\n"
        assert book.page_count == 412

    def test_page_count_rejects_float_and_bool(self, capsys):
        """floats and booleans are not valid page counts"""
        book = Book("Dune", 412)
        book.page_count = 12.5
        book.page_count = True
        out = capsys.readouterr().out
        assert out.count("page_count must be an integer") == 2
        assert book.page_count == 412

    def test_invalid_page_count_in_constructor_prints_message(self, capsys):
        """prints the message when created with a bad page_count"""
        Book("Dune", "lots")
        assert capsys.readouterr().out == "page_count must be an integer\n"

    def test_turn_page_prints_message(self, capsys):
        """turn_page prints the expected message"""
        Book("Dune", 412).turn_page()
        assert capsys.readouterr().out == "Flipping the page...wow, you read fast!\n"
