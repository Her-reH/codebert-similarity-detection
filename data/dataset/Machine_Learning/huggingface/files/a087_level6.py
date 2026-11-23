def is_subset(arr1, arr2):
    """
    Check if arr2 is a subset of arr1 using list comprehension and all().
    :param arr1: The main array
    :param arr2: The array to check if it's a subset
    :return: True if arr2 is a subset of arr1, otherwise False
    """
    return all(element in arr1 for element in arr2)
