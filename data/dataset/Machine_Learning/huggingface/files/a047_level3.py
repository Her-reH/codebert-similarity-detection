def clear_tuple(test_tup):
    # Convert the tuple to a list for modification
    temp = list(test_tup)
    # Clear all elements from the list
    temp.clear()
    # Convert the empty list back to a tuple
    test_tup = tuple(temp)
    # Return the empty tuple
    return test_tup
