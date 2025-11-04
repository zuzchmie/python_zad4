def sum_seq(sequence):
    if not isinstance(sequence, (list, tuple)):
        raise ValueError("Argument sequence musi być listą lub krotką.")
    total = 0
    for item in sequence:
        if isinstance(item, (list, tuple)):
            total += sum_seq(item)
        elif isinstance(item, (int, float)):
            total += item
        else:
            raise ValueError("Sekwencja może zawierać tylko liczby lub podsekwencje.")
    return total

print(sum_seq([1,(2,3),[4,(5,6)],7]))