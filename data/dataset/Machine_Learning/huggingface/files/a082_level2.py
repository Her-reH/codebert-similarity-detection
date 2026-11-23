def calculate_even_at_even_positions(numbers, size):
    index = 0
    total = 0
    for index in range(0, size, 2):
        if (numbers[index] % 2 == 0):
            total += numbers[index]
    return total
