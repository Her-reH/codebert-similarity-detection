def count_element_in_list(list1, x):
    ctr = 0
    for sublist in list1:
        if x in sublist:
            ctr += 1
    return ctr
