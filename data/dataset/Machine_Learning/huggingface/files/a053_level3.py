def group_keyvalue(l):
    # Initialize an empty dictionary to store the grouped results
    result = {}
    # Iterate through each key-value pair in the input list
    for k, v in l:
        # Group values by their corresponding keys
        result.setdefault(k, []).append(v)
    # Return the final grouped dictionary
    return result
