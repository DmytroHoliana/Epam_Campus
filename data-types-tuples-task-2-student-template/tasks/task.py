from typing import Any, Tuple, List

def get_pairs(lst: List) -> List[Tuple]:
    if len(lst) <= 1:
        return []

    pairs = []

    for i in range(len(lst) - 1):
        pair = (lst[i], lst[i + 1])
        pairs.append(pair) 

    return pairs