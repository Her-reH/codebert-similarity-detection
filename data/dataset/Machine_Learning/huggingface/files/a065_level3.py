def count_element_in_list(list1, x):
    # Initialize a counter to keep track of occurrences
    ctr = 0
    # Iterate through each element in the list
    for i in range(len(list1)):
        # Check if the element x is present in the current sublist
        if x in list1[i]:
            # Increment the counter if x is found
            ctr += 1
    # Return the total count of occurrences
    return ctr
