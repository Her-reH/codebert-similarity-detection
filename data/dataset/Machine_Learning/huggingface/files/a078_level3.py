def largest_neg(list1):
    # Initialize max with the first element of the list
    max = list1[0]
    # Iterate through each element in the list
    for x in list1:
        # Check if the current element is smaller than max
        if x < max:
            # Update max to the current element
            max = x
    # Return the largest negative number found
    return max
