import time
import inspect

def log(fn):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = fn(*args, **kwargs)
        t = time.time() - start

        sig = inspect.signature(fn)
        names = [p.name for p in sig.parameters.values()
                 if p.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)]

        parts = []
        for name, val in zip(names, args):
            parts.append(f"{name}={val}")
        args_str = ", ".join(parts)

        kw_parts = []
        for k, v in kwargs.items():
            kw_parts.append(f"{k}={v}")
        kwargs_str = ", ".join(kw_parts)

        line = f"{fn.__name__}; args: {args_str}; kwargs: {kwargs_str}; execution time: {t:.2f} sec.\n"
        f = open("log.txt", "a")
        f.write(line)
        f.close()

        return result
    return wrapper
