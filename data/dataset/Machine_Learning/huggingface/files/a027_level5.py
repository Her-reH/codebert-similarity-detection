def max_adjacent_product(numbers):
    max_product = float('-inf')
    for i in range(len(numbers) - 1):
        current_product = numbers[i] * numbers[i + 1]
        if current_product > max_product:
            max_product = current_product
    return max_product
