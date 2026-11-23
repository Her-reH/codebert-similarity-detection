def check_valid(test_tup):
    # Check if all elements in the tuple are True
    validation = map(lambda ele: bool(ele), test_tup)
    result = all(validation)
    return result
