def validate_tuple(input_tuple):
    result = not any(map(lambda element: not element, input_tuple))
    return result
