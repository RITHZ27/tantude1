def swap_numbers(a, b):
    a, b = b, a
    return a, b

x, y = swap_numbers(5, 10)
print(f"x is now {x}, y is now {y}")