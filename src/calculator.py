def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Division durch 0 ist nicht erlaubt")

    return a / b