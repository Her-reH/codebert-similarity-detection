def eliminate_spaces(input_string):
    """
    Remove all spaces from the input string using a list comprehension.
    :param input_string: The string to process
    :return: The string without any spaces
    """
    return ''.join([char for char in input_string if char != ' '])
