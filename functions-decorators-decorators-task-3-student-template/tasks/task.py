from functools import wraps

def validate(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for arg in list(args) + list(kwargs.values()):
            if not (0 <= arg <= 256):
                return "Function call is not valid!"
        return func(*args, **kwargs)
    return wrapper

@validate
def set_pixel(r, g, b):
    return "Pixel created!"