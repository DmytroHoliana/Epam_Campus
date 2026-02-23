class NameControl:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name
        self.field_name = name

    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if hasattr(obj, self.private_name):
            if self.field_name == "author":
                raise ValueError("Author can not be changed.")
            else:
                raise ValueError("Name can not be changed.")
        setattr(obj, self.private_name, value)


class PriceControl:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if not (0 <= value <= 100):
            raise ValueError("Price must be between 0 and 100.")
        setattr(obj, self.private_name, value)


class Book:
    author = NameControl()
    name = NameControl()
    price = PriceControl()

    def __init__(self, author, name, price):
        self.author = author
        self.name = name
        self.price = price
