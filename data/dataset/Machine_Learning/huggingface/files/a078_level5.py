def largest_neg(list1):
    max_val = list1[0]
    i = 0
    while i < len(list1):
        if list1[i] < max_val:
            max_val = list1[i]
        i += 1
    return max_val
