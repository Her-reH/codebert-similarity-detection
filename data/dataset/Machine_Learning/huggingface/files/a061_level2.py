def sum_adjacent_elements(input_tuple):
    result = tuple(x + y for x, y in zip(input_tuple, input_tuple[1:]))
    return result
