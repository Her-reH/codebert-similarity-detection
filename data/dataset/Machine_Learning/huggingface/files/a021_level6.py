def find_min_positions(lst):
    """
    Find the positions of the minimum value in a list.
    :param lst: The input list
    :return: A list of indices where the minimum value occurs
    """
    min_val = float('inf')
    min_indices = []

    for idx, value in enumerate(lst):
        if value < min_val:
            min_val = value
            min_indices = [idx]
        elif value == min_val:
            min_indices.append(idx)

    return min_indices
