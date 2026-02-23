import string


class Cipher:
    def __init__(self, keyword: str):
        keyword = keyword.lower()

        seen = set()
        key_unique = []
        for ch in keyword:
            if ch.isalpha() and ch not in seen:
                seen.add(ch)
                key_unique.append(ch)

        alphabet = string.ascii_lowercase
        rest = [ch for ch in alphabet if ch not in seen]

        self.plain = alphabet
        self.cipher = "".join(key_unique + rest)

        self.encode_map = dict(zip(self.plain, self.cipher))
        self.decode_map = dict(zip(self.cipher, self.plain))

    def encode(self, text: str) -> str:
        result = []
        for ch in text:
            if ch.lower() in self.encode_map:
                coded = self.encode_map[ch.lower()]
                result.append(coded.upper() if ch.isupper() else coded)
            else:
                result.append(ch)
        return "".join(result)

    def decode(self, text: str) -> str:
        result = []
        for ch in text:
            if ch.lower() in self.decode_map:
                decoded = self.decode_map[ch.lower()]
                result.append(decoded.upper() if ch.isupper() else decoded)
            else:
                result.append(ch)
        return "".join(result)
