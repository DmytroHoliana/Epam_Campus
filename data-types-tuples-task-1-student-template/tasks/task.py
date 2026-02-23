from typing import Tuple

def get_tuple(num: int) -> Tuple[int, ...]:
    num_str = str(num)
    digits = []
    
    for ch in num_str:
        digits.append(int(ch))
    
    result = tuple(digits)
    
    return result