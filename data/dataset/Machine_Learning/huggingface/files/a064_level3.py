def check_smaller(test_tup1, test_tup2):
    # Verify if every element in the first tuple is greater than the corresponding element in the second tuple
    res = all(x > y for x, y in zip(test_tup1, test_tup2))
    # Return the result of the comparison
    return (res)
