def unique_sublists(list1):
    # Initialize an empty dictionary to store the results
    result = {}
    # Iterate through each sublist in the input list
    for l in list1:
        # Use tuple(l) as the key and append 1 to the list
        result.setdefault(tuple(l), list()).append(1)
    # Update the dictionary to store the sum of 1s for each key
    for a, b in result.items():
        result[a] = sum(b)
    # Return the final dictionary with counts
    return result
