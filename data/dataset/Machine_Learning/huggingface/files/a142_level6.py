def find_Sum(arr, n):
    """
    Calculate the sum of elements in the array that appear more than once.
    :param arr: The input array
    :param n: The size of the array (unused in this implementation)
    :return: The sum of duplicate elements
    """
    frequency = {}
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1
    
    total = 0
    for num, count in frequency.items():
        if count > 1:
            total += num * count
    
    return total
