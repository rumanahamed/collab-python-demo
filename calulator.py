def add_numbers(a, b):
    return a + b


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


if __name__ == "__main__":
    x = 10
    y = 5

    print("Addition:", add_numbers(x, y))
    print("Subtraction:", subtract_numbers(x, y))
    print("Multiplication:", multiply_numbers(x, y))
    print("Division:", divide_numbers(x, y))

