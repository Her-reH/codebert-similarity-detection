def sort_by_dnf(arr, n):
    """
    Sort an array containing 0s, 1s, and 2s using a counting-based approach.
    :param arr: The array to be sorted
    :param n: The length of the array
    :return: The sorted array
    """
    count_0 = arr.count(0)
    count_1 = arr.count(1)
    count_2 = arr.count(2)
    
    # Reconstruct the array based on counts
    arr[:count_0] = [0] * count_0
    arr[count_0:count_0 + count_1] = [1] * count_1
    arr[count_0 + count_1:] = [2] * count_2
    
    return arr
