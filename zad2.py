def make_ruler(n):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Argument n musi być dodatnią liczbą całkowitą.")

    top = "|...." * n + "|"
    numbers = "0"
    for y in range(1, n + 1):
        numbers += str(y).rjust(5)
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

print(make_ruler(15))
print(make_grid(3, 4))
