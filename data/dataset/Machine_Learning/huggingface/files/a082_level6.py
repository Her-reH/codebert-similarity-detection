def sum_even_at_even_positions(array, size):
    """
    Calculate the sum of even numbers located at even indices in the array.
    :param array: The input array of integers
    :param size: The size of the array
    :return: The sum of even numbers at even indices
    """
    return sum(array[i] for i in range(0, size, 2) if array[i] % 2 == 0)
