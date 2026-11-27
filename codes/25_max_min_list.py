def find_max_min(numbers):
    if not numbers:
        raise ValueError("Empty list")
    maximum = minimum = numbers[0]
    for n in numbers:
        if n > maximum:
            maximum = n
        if n < minimum:
            minimum = n
    return maximum, minimum
