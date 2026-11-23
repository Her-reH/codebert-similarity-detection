def nth_nums(nums, n):
    """
    Calculate the nth power of each number in the list.
    :param nums: List of numbers
    :param n: The exponent
    :return: List of numbers raised to the nth power
    """
    result = []
    for num in nums:
        result.append(pow(num, n))
    return result
