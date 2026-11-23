def check_distinct(test_tup):
    # Initialize the result as True
    res = True
    # Create an empty set to track seen elements
    temp = set()
    # Iterate through each element in the tuple
    for ele in test_tup:
        # If the element is already in the set, mark as not distinct
        if ele in temp:
            res = False
            break
        # Add the element to the set
        temp.add(ele)
    # Return the final result
    return res
