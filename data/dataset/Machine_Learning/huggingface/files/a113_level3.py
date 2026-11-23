def join_tuples(test_list):
    # Initialize an empty list to store the result
    res = []
    # Iterate through each tuple in the input list
    for sub in test_list:
        # Check if the last element in 'res' has the same first element as the current tuple
        if res and res[-1][0] == sub[0]:
            # If yes, extend the last element in 'res' with the remaining elements of the current tuple
            res[-1].extend(sub[1:])
        else:
            # If not, append the current tuple as a new list to 'res'
            res.append([ele for ele in sub])
    # Convert the lists inside 'res' back to tuples
    res = list(map(tuple, res))
    # Return the final result
    return res
