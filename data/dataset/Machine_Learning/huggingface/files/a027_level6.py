def max_adjacent_product(nums):
    """
    Calculate the maximum product of adjacent numbers in a list.
    :param nums: List of numbers
    :return: Maximum product of adjacent numbers
    """
    max_product = float('-inf')  # Initialize with negative infinity
    for i in range(len(nums) - 1):
        current_product = nums[i] * nums[i + 1]
        if current_product > max_product:
            max_product = current_product
    return max_product
