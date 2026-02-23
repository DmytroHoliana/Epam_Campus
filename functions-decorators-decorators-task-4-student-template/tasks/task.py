def decorator_apply(lambda_func):
    def decorator(inner_fn):
        def wrapper(arg):
            res = inner_fn(arg)
            return lambda_func(res)
        return wrapper
    return decorator


@decorator_apply(lambda user_id: user_id + 1)
def return_user_id(num: int) -> int:
    return num
