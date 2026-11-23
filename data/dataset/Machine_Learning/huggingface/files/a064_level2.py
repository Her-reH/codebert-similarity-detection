def compare_tuples(tuple1, tuple2):
    result = all(a > b for a, b in zip(tuple1, tuple2))
    return result
