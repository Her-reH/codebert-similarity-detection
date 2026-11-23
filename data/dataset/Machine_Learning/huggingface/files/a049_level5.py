def string_to_float_tuple(input_str):
    """
    Convert a string of comma-separated numbers into a tuple of floats.
    :param input_str: The string containing comma-separated numbers
    :return: A tuple of float values
    """
    numbers = input_str.split(', ')
    float_list = []
    for num in numbers:
        float_list.append(float(num))
    return tuple(float_list)
