def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Argument n musi być nieujemną liczbą całkowitą.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial(7))  