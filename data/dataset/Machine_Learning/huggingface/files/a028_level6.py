def check_monotonicity(arr):
    """
    Determine if the given array is monotonic (either entirely non-increasing or non-decreasing).
    :param arr: The input array to check
    :return: True if the array is monotonic, False otherwise
    """
    increasing = decreasing = True

    for i in range(len(arr) - 1):
        if arr[i] < arr[i + 1]:
            decreasing = False
        if arr[i] > arr[i + 1]:
            increasing = False

    return increasing or decreasing
