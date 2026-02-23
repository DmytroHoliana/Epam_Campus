class Pagination:
    def __init__(self, text: str, page_size: int):
        self.text = text
        self.page_size = page_size
        self.pages = []

        i = 0
        while i < len(text):
            self.pages.append(text[i:i + page_size])
            i += page_size

    @property
    def item_count(self):
        return len(self.text)

    @property
    def page_count(self):
        return len(self.pages)

    def count_items_on_page(self, page_index: int):
        if page_index < 0 or page_index >= self.page_count:
            raise Exception("Invalid index. Page is missing")
        return len(self.pages[page_index])

    def display_page(self, page_index: int):
        if page_index < 0 or page_index >= self.page_count:
            raise Exception("Invalid index. Page is missing")
        return self.pages[page_index]

    def find_page(self, query):
        result = []
        text = self.text

        start = 0
        while True:
            pos = text.find(query, start)
            if pos == -1:
                break

            start_page = pos // self.page_size
            end_page = (pos + len(query) - 1) // self.page_size

            for i in range(start_page, end_page + 1):
                if i not in result:
                    result.append(i)

            start = pos + 1

        if not result:
            raise Exception(f"'{query}' is missing on the pages")

        return result
