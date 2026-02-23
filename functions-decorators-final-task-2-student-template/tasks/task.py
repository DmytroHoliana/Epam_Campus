from typing import List

def split_by_index(s: str, indexes: List[int]) -> List[str]:
    result = []
    n = len(s)
    good = []
    for i in indexes:
        if 0 <= i <= n:
            good.append(i)
    good = sorted(set(good))
    if not good:
        return [s]
    start = 0
    for idx in good:
        if idx > start:
            result.append(s[start:idx])
            start = idx
    if start < n:
        result.append(s[start:])
    return result
