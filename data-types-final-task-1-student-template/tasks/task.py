from typing import Any, Dict, List, Set

def check(dict_list: List[Dict[Any, Any]]) -> Set[Any]:
    unique_values = set()
    
    for d in dict_list:
        for value in d.values():
            unique_values.add(value) 
    
    return unique_values