def compute_remainder(elements, length, divisor):
    """
    Calculate the remainder of the product of all elements in the array when divided by the divisor.
    :param elements: List of integers
    :param length: Length of the list
    :param divisor: The divisor
    :return: Remainder of the product
    """
    product = 1
    for element in elements:
        product = (product * element) % divisor
    return product
