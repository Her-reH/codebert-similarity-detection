def tuple_modulo(tuple1, tuple2):
    """
    Calculate the modulo of corresponding elements in two tuples.
    :param tuple1: The first tuple of integers
    :param tuple2: The second tuple of integers
    :return: A tuple containing the modulo results
    """
    result = []
    for i in range(len(tuple1)):
        result.append(tuple1[i] % tuple2[i])
    return tuple(result)
