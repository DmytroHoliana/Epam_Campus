class HistoryDict:
    def __init__(self, data=None):
        if data is None:
            self.data = {}
        else:
            self.data = dict(data)
        self.history = []

    def set_value(self, key, value):
        self.data[key] = value
        self.history.append(key)
        if len(self.history) > 5:
            self.history.pop(0)

    def get_history(self):
        return self.history
