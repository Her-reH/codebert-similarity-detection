def check_even_product(array):
    """
    Check if the product of elements in the array is even.
    :param array: List of integers
    :return: True if the product is even, False otherwise
    """
    product = 1
    for num in array:
        product *= num
    return product % 2 == 0
