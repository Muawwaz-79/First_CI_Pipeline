def is_armstrong(number):
    if number < 0:
        return False
    digits = str(number)
    total = 0
    for d in digits:
        total += int(d) ** len(digits)
    return total == number
