def pair_wise(l1):
    # Initialize an empty list to store pairs
    temp = []
    # Iterate through the list to create pairs
    for i in range(len(l1) - 1):
        # Extract current and next elements
        current_element, next_element = l1[i], l1[i + 1]
        # Form a tuple with the pair
        x = (current_element, next_element)
        # Add the tuple to the list
        temp.append(x)
    # Return the list of pairs
    return temp
