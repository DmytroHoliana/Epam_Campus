class Currency:
    rate = 1.0
    code = ""

    def __init__(self, value):
        self.value = float(value)

    @classmethod
    def course(cls, other):
        value = cls.rate / other.rate
        return f"{value} {other.code} for 1 {cls.code}"

    def to_currency(self, other):
        new_value = self.value * self.rate / other.rate
        return other(new_value)

    def __add__(self, other):
        converted = other.to_currency(self.__class__)
        return self.__class__(self.value + converted.value)

    def __eq__(self, other):
        converted = other.to_currency(self.__class__)
        return self.value == converted.value

    def __lt__(self, other):
        converted = other.to_currency(self.__class__)
        return self.value < converted.value

    def __gt__(self, other):
        converted = other.to_currency(self.__class__)
        return self.value > converted.value

    def __str__(self):
        return f"{self.value} {self.code}"


class Euro(Currency):
    rate = 1
    code = "EUR"


class Dollar(Currency):
    rate = 0.5
    code = "USD"


class Pound(Currency):
    rate = 0.01
    code = "GBP"
