from typing import Dict, Any, Callable, Iterable, List

DataType = Iterable[Dict[str, Any]]
ModifierFunc = Callable[[DataType], DataType]


def query(data: DataType, selector: ModifierFunc, *filters: ModifierFunc) -> DataType:
    result = data
    for f in filters:
        result = f(result)
    result = selector(result)
    return result


def select(*columns: str) -> ModifierFunc:
    def apply(data: DataType) -> List[Dict[str, Any]]:
        result = []
        for item in data:
            new_item = {}
            for col in columns:
                if col in item:
                    new_item[col] = item[col]
            result.append(new_item)
        return result
    return apply


def field_filter(column: str, *values: Any) -> ModifierFunc:
    def apply(data: DataType) -> List[Dict[str, Any]]:
        result = []
        for item in data:
            if item.get(column) in values:
                result.append(item)
        return result
    return apply
