def validate_tuple(test_tup):
    for ele in test_tup:
        if not ele:
            return False
    return True
