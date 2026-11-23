def position_min(list1):
    # Find the minimum value in the list
    min_val = min(list1)
    
    # Initialize an empty list to store positions
    min_result = []
    
    # Iterate through the list to find indices of the minimum value
    for i, j in enumerate(list1):
        if j == min_val:
            min_result.append(i)
    
    # Return the list of positions
    return min_result
