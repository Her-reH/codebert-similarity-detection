def string_to_float_tuple(input_str):
    """
    Convert a string of comma-separated numbers into a tuple of floats.
    :param input_str: The string containing comma-separated numbers
    :return: A tuple of float values
    """
    # Split the string by commas and strip whitespace
    parts = [part.strip() for part in input_str.split(',')]
    # Convert each part to a float and create a tuple
    return tuple(float(part) for part in parts)
