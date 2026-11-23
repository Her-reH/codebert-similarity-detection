def clear_tuple(test_tup):
    # Convert the tuple to a list
    temp = list(test_tup)
    # Clear the list
    temp.clear()
    # Convert the cleared list back to a tuple
    test_tup = tuple(temp)
    # Return the cleared tuple
    return test_tup
