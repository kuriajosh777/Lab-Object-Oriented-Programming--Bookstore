# Bookstore (OOP Lab)

Two Python classes that model items in a bookstore: a `Book` that can be read online and a `Coffee` sold at the store counter. Built for the Object Oriented Programming Bookstore lab.

## Features

- `Book`: stores a title and page count, validates the page count, and can turn a page
- `Coffee`: stores a size and price, validates the size, and can receive a tip
- Validation through `@property` getters and setters

## Project Structure

```
.
├── lib/
│   ├── book.py
│   └── coffee.py
├── testing/
│   ├── book_test.py
│   └── coffee_test.py
├── Pipfile
└── README.md
```

## Requirements

- Python 3
- pipenv
- pytest (installed through the Pipfile)

## Setup

```bash
git clone https://github.com/kuriajosh777/Lab-Object-Oriented-Programming--Bookstore.git
cd Lab-Object-Oriented-Programming--Bookstore
pipenv install
pipenv shell
```

## Running the Tests

```bash
pytest -x                          # all tests
pytest -x testing/book_test.py     # Book only
pytest -x testing/coffee_test.py   # Coffee only
```

The optional `-x` flag stops at the first failure.

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("Dune", 412)
book.turn_page()           # Flipping the page...wow, you read fast!
book.page_count = "many"   # page_count must be an integer

coffee = Coffee("Medium", 5)
coffee.tip()               # This coffee is great, here's a tip!
print(coffee.price)        # 6
coffee.size = "Huge"       # size must be Small, Medium, or Large
```

## API

### `Book(title, page_count)`

| Member | Description |
| --- | --- |
| `title` | Book title (required) |
| `page_count` | Must be an integer. Otherwise prints `page_count must be an integer` and keeps the previous value |
| `turn_page()` | Prints `Flipping the page...wow, you read fast!` |

### `Coffee(size, price)`

| Member | Description |
| --- | --- |
| `size` | Must be `Small`, `Medium`, or `Large`. Otherwise prints `size must be Small, Medium, or Large` and keeps the previous value |
| `price` | Price of the coffee (required) |
| `tip()` | Prints `This coffee is great, here's a tip!` and increases `price` by 1 |

## Notes

- If an invalid `page_count` or `size` is passed when creating an object, the attribute is never set, so reading it raises an `AttributeError`.
- `bool` values are rejected for `page_count` even though `bool` is a subclass of `int` in Python.

## Git Workflow

1. Create a feature branch
2. Build the `Book` class, then the `Coffee` class
3. Push the branch and open a pull request on GitHub
4. Merge to `main`

## Resources

- [Python: Classes](https://docs.python.org/3/tutorial/classes.html)
- [Lab repo: Python OOP 1](https://github.com/learn-co-curriculum/python-oop1-lab)
