def increasing_trend(nums):
    # Check if the list is sorted by comparing it to its sorted version
    is_sorted = sorted(nums) == nums
    # Return the result of the comparison
    return is_sorted
