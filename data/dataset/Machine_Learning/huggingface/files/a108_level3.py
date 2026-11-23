def nth_nums(nums, n):
    # Compute the nth power of each number in the list
    nth_nums = list(map(lambda x: x ** n, nums))
    # Return the list of nth powers
    return nth_nums
