def extract_index_list(l1, l2, l3):
    # Initialize an empty list to store the common elements
    result = []
    # Iterate through the three lists simultaneously
    for m, n, o in zip(l1, l2, l3):
        # Check if the elements in all three lists are equal
        if (m == n == o):
            # Append the common element to the result list
            result.append(m)
    # Return the list of common elements
    return result
