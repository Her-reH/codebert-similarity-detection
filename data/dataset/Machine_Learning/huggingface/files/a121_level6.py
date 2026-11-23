def sum_three_smallest_nums(lst):
    """
    Calculate the sum of the three smallest positive numbers in a list.
    :param lst: List of numbers
    :return: Sum of the three smallest positive numbers
    """
    positive_nums = []
    for num in lst:
        if num > 0:
            positive_nums.append(num)
    
    if len(positive_nums) < 3:
        return sum(positive_nums)
    
    smallest = []
    for _ in range(3):
        min_num = min(positive_nums)
        smallest.append(min_num)
        positive_nums.remove(min_num)
    
    return sum(smallest)
