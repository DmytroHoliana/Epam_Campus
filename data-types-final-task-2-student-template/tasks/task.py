from typing import List

def check(row_start: int, row_end: int,
                             column_start: int, column_end: int) -> List[List[int]]:
    result = []
    
    for row in range(row_start, row_end + 1):
        row_values = []
        for col in range(column_start, column_end + 1):
            value = row * col
            row_values.append(value)
        result.append(row_values)
    
    return result