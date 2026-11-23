def calculate_even_sum_at_even_positions(numbers, size):
    total = 0
    for index in range(0, size):
        if index % 2 == 0 and numbers[index] % 2 == 0:
            total += numbers[index]
    return total
