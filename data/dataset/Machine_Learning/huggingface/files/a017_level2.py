def filter_even_numbers(numbers):
    for num in numbers:
        if num % 2 != 0:
            numbers.remove(num)
    return numbers
