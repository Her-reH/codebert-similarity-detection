def count_elim(num):
    # Initialize a counter to track the number of elements
    count_elim = 0
    # Iterate through each element in the input list
    for n in num:
        # If the element is a tuple, stop counting
        if isinstance(n, tuple):
            break
        # Increment the counter for non-tuple elements
        count_elim += 1
    # Return the total count of elements before the first tuple
    return count_elim
