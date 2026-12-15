class Coffee:
    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self.size = size  # goes through the setter below
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in Coffee.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
