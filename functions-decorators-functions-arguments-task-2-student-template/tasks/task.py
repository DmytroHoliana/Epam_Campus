def union(*args):
    result = set()
    for arg in args:
        result = result.union(set(arg))
    return result


def intersect(*args):
    if not args:
        return set()
    result = set(args[0])
    for arg in args[1:]:
        result = result.intersection(set(arg))
    return result
