def divide(str_with_ints: str):
    try:
        parts = str_with_ints.split()
        a = int(parts[0])
        b = int(parts[1])
        return a / b
    except Exception as e:
        return f"Error code: {e}"
