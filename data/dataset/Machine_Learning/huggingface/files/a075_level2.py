def verify_Sequence(nums):
    return sorted(nums) == list(range(min(nums), max(nums) + 1))
