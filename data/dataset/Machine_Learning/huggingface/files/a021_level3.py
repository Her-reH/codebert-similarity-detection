def position_min(list1):
    # Find the smallest value in the list
    min_val = min(list1)
    # Identify all positions where the smallest value occurs
    min_result = [i for i, j in enumerate(list1) if j == min_val]
    # Return the list of positions
    return min_result
