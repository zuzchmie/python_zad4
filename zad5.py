def odwracanie_iter(L, left, right):
    if not isinstance(L, list):
        raise ValueError("Argument L musi być listą.")
    if not (isinstance(left, int) and isinstance(right, int)):
        raise ValueError("Indeksy left i right muszą być liczbami całkowitymi.")
    if left < 0 or right >= len(L) or left > right:
        raise ValueError("Nieprawidłowy zakres indeksów.")

    while left < right:
        L[left], L[right] = L[right], L[left]
        left += 1
        right -= 1
    return L

def odwracanie_rek(L, left, right):
    if not isinstance(L, list):
        raise ValueError("Argument L musi być listą.")
    if not (isinstance(left, int) and isinstance(right, int)):
        raise ValueError("Indeksy left i right muszą być liczbami całkowitymi.")
    if left < 0 or right >= len(L):
        raise ValueError("Nieprawidłowy zakres indeksów.")
    if left >= right:
        return L
    L[left], L[right] = L[right], L[left]
    return odwracanie_rek(L, left + 1, right - 1)


print(odwracanie_iter([1,2,3,4,5,6], 1, 5))
print(odwracanie_rek([1,2,3,4,5,6], 1, 4))