def mean(numbers):
    total = 0

    if len(numbers) == 0:
        return 0

    for number in numbers:
        total += number

    return total / len(numbers)