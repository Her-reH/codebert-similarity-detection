def sum_three_smallest_nums(lst):
    # Filter positive numbers
    positive_numbers = [x for x in lst if x > 0]
    # Sort the filtered list
    sorted_numbers = sorted(positive_numbers)
    # Take the first three elements
    smallest_three = sorted_numbers[:3]
    # Return their sum
    return sum(smallest_three)
