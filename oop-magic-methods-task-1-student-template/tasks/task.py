class Counter:
    def __init__(self, values):
        self.values = values

    def __add__(self, other):
        result = []
        for v in self.values:
            result.append(f"{v} {other}")
        return result
