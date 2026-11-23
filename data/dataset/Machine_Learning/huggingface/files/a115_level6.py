def find_dissimilar(tuple1, tuple2):
    """
    Find dissimilar elements between two tuples.
    :param tuple1: The first tuple
    :param tuple2: The second tuple
    :return: A tuple containing elements that are not common in both tuples
    """
    dissimilar = []
    for item in tuple1:
        if item not in tuple2:
            dissimilar.append(item)
    for item in tuple2:
        if item not in tuple1:
            dissimilar.append(item)
    return tuple(dissimilar)
