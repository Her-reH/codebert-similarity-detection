def largest_neg(list1):
    # Initialize max with the first element of the list
    max = list1[0]
    
    # Iterate through the list to find the largest negative number
    for x in list1:
        # Update max if the current element is smaller
        if x < max:
            max = x
    
    # Return the largest negative number
    return max
