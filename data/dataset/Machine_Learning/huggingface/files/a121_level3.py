def sum_three_smallest_nums(lst):
    # Calculate the sum of the three smallest positive numbers in the list
    # Filter out non-positive numbers, sort the remaining, and sum the first three
    return sum(sorted([x for x in lst if x > 0])[:3])
