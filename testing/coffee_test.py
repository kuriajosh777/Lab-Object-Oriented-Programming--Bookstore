import pytest

from lib.coffee import Coffee


class TestCoffee:
    """Tests for the Coffee class in lib/coffee.py"""

    def test_is_class(self):
        """is a class with the name 'Coffee'"""
        assert isinstance(Coffee("Medium", 5), Coffee)

    def test_size_and_price_set(self):
        """stores the size and price passed in"""
        coffee = Coffee("Large", 4)
        assert coffee.size == "Large"
        assert coffee.price == 4

    def test_requires_size_and_price(self):
        """raises TypeError if size or price is missing"""
        with pytest.raises(TypeError):
            Coffee()
        with pytest.raises(TypeError):
            Coffee("Small")

    @pytest.mark.parametrize("size", ["Small", "Medium", "Large"])
    def test_valid_sizes(self, size):
        """accepts Small, Medium and Large"""
        coffee = Coffee("Small", 3)
        coffee.size = size
        assert coffee.size == size

    def test_invalid_size_prints_message(self, capsys):
        """prints a message and keeps the old size for an invalid size"""
        coffee = Coffee("Small", 3)
        coffee.size = "Huge"
        assert capsys.readouterr().out == "size must be Small, Medium, or Large\n"
        assert coffee.size == "Small"

    def test_size_is_case_sensitive(self, capsys):
        """lowercase sizes are not valid"""
        coffee = Coffee("Small", 3)
        coffee.size = "large"
        assert "size must be Small, Medium, or Large" in capsys.readouterr().out
        assert coffee.size == "Small"

    def test_invalid_size_in_constructor_prints_message(self, capsys):
        """prints the message when created with a bad size"""
        Coffee("Venti", 5)
        assert capsys.readouterr().out == "size must be Small, Medium, or Large\n"

    def test_tip_prints_message(self, capsys):
        """tip prints the expected message"""
        Coffee("Medium", 5).tip()
        assert capsys.readouterr().out == "This coffee is great, here's a tip!\n"

    def test_tip_increases_price_by_one(self):
        """tip raises the price by 1 each time"""
        coffee = Coffee("Medium", 5)
        coffee.tip()
        assert coffee.price == 6
        coffee.tip()
        assert coffee.price == 7
