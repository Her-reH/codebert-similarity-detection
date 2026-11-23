def binary_to_decimal(binary_str):
    """
    Convert a binary string to its decimal equivalent.
    :param binary_str: A string representing a binary number
    :return: The decimal equivalent of the binary string
    """
    decimal = 0
    for index, char in enumerate(reversed(binary_str)):
        if char == '1':
            decimal += 2 ** index
    return decimal
