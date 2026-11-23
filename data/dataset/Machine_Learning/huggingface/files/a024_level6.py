def generate_adjacent_coordinates(elements, current=[]):
    if not elements:
        return [current]
    else:
        adjacent_values = range(elements[0] - 1, elements[0] + 2)
        result = []
        for value in adjacent_values:
            result.extend(generate_adjacent_coordinates(elements[1:], current + [value]))
        return result

def compute_coordinates(input_tuple):
    return generate_adjacent_coordinates(input_tuple)
