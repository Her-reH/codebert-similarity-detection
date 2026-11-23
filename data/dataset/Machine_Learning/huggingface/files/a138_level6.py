def modified_encode(alist):
    """
    Encodes a list by counting consecutive duplicates and representing them as [count, element].
    Single elements are left unchanged.
    :param alist: The input list to encode
    :return: The encoded list
    """
    encoded_list = []
    i = 0
    while i < len(alist):
        current = alist[i]
        count = 1
        while i + count < len(alist) and alist[i + count] == current:
            count += 1
        if count > 1:
            encoded_list.append([count, current])
        else:
            encoded_list.append(current)
        i += count
    return encoded_list
