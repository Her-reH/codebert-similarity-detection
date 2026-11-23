def Split(list):
    # Initialize an empty list to store even numbers
    ev_li = []
    # Iterate through each element in the input list
    for i in list:
        # Check if the current element is even
        if (i % 2 == 0):
            # If even, add it to the even list
            ev_li.append(i)
    # Return the list of even numbers
    return ev_li
