def count_element_in_list(list1, x):
    ctr = 0
    i = 0
    while i < len(list1):
        if x in list1[i]:
            ctr += 1
        i += 1
    return ctr
