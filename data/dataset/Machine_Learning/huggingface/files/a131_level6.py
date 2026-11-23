def count_lowercase_chars(input_string):
    """
    Count the number of lowercase letters in a given string.
    :param input_string: The string to analyze
    :return: The count of lowercase letters
    """
    return sum(1 for char in input_string if char.islower())
