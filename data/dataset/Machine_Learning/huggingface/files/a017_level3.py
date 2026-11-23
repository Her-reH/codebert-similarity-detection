def remove_odd(l):
    # Iterate through each element in the list
    for i in l:
        # Check if the element is odd
        if i % 2 != 0:
            # Remove the odd element from the list
            l.remove(i)
    # Return the modified list
    return l
