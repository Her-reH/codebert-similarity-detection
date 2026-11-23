def find_min_positions(lst):
    min_value = lst[0]
    positions = []
    for index, value in enumerate(lst):
        if value < min_value:
            min_value = value
            positions = [index]
        elif value == min_value:
            positions.append(index)
    return positions
