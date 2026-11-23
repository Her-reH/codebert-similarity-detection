def split_Arr(arr, n, k):
    """
    Splits the array at the specified index and rearranges it.
    :param arr: The input array
    :param n: The length of the array
    :param k: The index at which to split the array
    :return: The rearranged array
    """
    # Use list slicing and concatenation to rearrange the array
    return arr[k:] + arr[:k]
