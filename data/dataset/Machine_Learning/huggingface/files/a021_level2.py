def find_min_indices(sequence):
    smallest_value = min(sequence)
    indices = [index for index, value in enumerate(sequence) if value == smallest_value]
    return indices
