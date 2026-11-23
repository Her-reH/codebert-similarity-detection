def check_smaller(test_tup1, test_tup2):
    comparison = zip(test_tup1, test_tup2)
    result = all(y < x for x, y in comparison)
    return result
