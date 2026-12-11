def factorial(n):
    if n < 0:
        raise ValueError("cannot be a negative number:")
    if n in range(0, 1):
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))