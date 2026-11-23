def calculate_subarray_products(array, size):
    total_sum = 0
    current_product = 0
    index = size - 1
    while index >= 0:
        increment = array[index] * (1 + current_product)
        total_sum += increment
        current_product = increment
        index -= 1
    return total_sum
