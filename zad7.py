def flatten(sequence):
    if not isinstance(sequence, (list, tuple)):
        raise ValueError("Argument sequence musi być listą lub krotką.")
    result = []
    for item in sequence:
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten([1,(2,3),[],[4,(5,6,7)],8,[9]]))