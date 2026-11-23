def adjacent_num_product(list_nums):
    # Compute the maximum product of adjacent pairs in the list
    return max(a*b for a, b in zip(list_nums, list_nums[1:]))
