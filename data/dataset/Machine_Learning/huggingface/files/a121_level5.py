def sum_three_smallest_nums(lst):
    positive_nums = []
    for num in lst:
        if num > 0:
            positive_nums.append(num)
    positive_nums.sort()
    return positive_nums[0] + positive_nums[1] + positive_nums[2]
