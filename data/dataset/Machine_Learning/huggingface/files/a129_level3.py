def check_K(test_tup, K):
    # Initialize the result as False
    res = False
    # Iterate through each element in the tuple
    for ele in test_tup:
        # Check if the current element matches K
        if ele == K:
            # If a match is found, set result to True and exit the loop
            res = True
            break
    # Return the final result
    return res
