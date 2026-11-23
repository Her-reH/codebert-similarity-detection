def calculate_subarray_products(array, size):
    """
    Calculate the sum of products of all subarrays.
    :param array: The input array
    :param size: The size of the array
    :return: The sum of products of all subarrays
    """
    total_sum = 0
    current_product = 1

    for i in range(size):
        current_product *= array[i]
        total_sum += current_product

    return total_sum
