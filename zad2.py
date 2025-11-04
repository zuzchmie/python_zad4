def make_ruler(n):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Argument n musi być dodatnią liczbą całkowitą.")

    top = "|...." * n + "|"
    numbers = ""
    for y in range(n + 1):
        my_numbers = str(y)
        spaces = 5 - len(my_numbers)
        numbers += my_numbers + " " * spaces

    return top + "\n" + numbers

def make_grid(rows, cols):
    if not (isinstance(rows, int) and isinstance(cols, int)):
        raise ValueError("Argumenty rows i cols muszą być liczbami całkowitymi.")
    if rows <= 0 or cols <= 0:
        raise ValueError("Wymiary siatki muszą być dodatnie.")

    horizontal = "+---" * cols + "+\n"
    vertical = "|   " * cols + "|\n"
    grid = ""

    for _ in range(rows):
        grid += horizontal + vertical
    grid += horizontal

    return grid

print(make_ruler(12))
print(make_grid(3, 4))
