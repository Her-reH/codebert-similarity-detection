def calculate_tuple_remainders(tuple1, tuple2):
    result = tuple(value1 % value2 for value1, value2 in zip(tuple1, tuple2))
    return result
