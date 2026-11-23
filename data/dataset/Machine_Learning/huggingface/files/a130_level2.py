def get_common_elements(list1, list2, list3):
    common_elements = []
    for x, y, z in zip(list1, list2, list3):
        if (x == y == z):
            common_elements.append(x)
    return common_elements
