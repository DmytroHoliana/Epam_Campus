from typing import List, Tuple

def sort_unique_elements(str_list: Tuple[str, ...]) -> List[str]:
    unique = []
    for w in str_list:
        if w not in unique:
            unique.append(w)
    unique.sort()
    return unique