def remove_replica(test_tup):
    """
    Remove duplicates from a tuple and replace duplicates with 'MSP'.
    :param test_tup: The input tuple
    :return: A tuple with duplicates replaced by 'MSP'
    """
    seen = {}
    result = []
    for item in test_tup:
        if item not in seen:
            seen[item] = True
            result.append(item)
        else:
            result.append('MSP')
    return tuple(result)
