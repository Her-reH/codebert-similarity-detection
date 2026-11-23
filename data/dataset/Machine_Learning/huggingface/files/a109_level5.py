def calculate_subarray_product_sum(array, size):
    total_sum = 0
    previous_product = 0
    for i in range(size - 1, -1, -1):
        current_product = array[i] * (1 + previous_product)
        total_sum += current_product
        previous_product = current_product
    return total_sum
