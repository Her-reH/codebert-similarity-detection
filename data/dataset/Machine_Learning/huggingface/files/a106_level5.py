def remove_all_spaces(text):
    """
    Remove all spaces from the input string using a loop.
    :param text: The input string
    :return: The string with all spaces removed
    """
    result = []
    for char in text:
        if not char.isspace():
            result.append(char)
    return ''.join(result)
