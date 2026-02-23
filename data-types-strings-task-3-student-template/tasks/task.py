def replacer(s: str) -> str:
    s = s.replace('"', '@')
    s = s.replace("'", '"')
    s = s.replace('@', "'")
    return s
