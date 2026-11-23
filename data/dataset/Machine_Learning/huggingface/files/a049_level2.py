def string_to_float_tuple(input_str):
    result = tuple(map(float, input_str.split(', ')))
    return result
