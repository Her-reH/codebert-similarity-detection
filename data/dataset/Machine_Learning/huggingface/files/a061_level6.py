def pairwise_sum(elements):
    """
    Calculate the sum of adjacent elements in a tuple.
    :param elements: The input tuple of numbers
    :return: A tuple containing the pairwise sums
    """
    result = []
    for idx in range(len(elements) - 1):
        result.append(elements[idx] + elements[idx + 1])
    return tuple(result)
