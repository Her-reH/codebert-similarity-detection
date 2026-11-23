def check_subset(list1, size1, list2, size2):
    unique_elements = set()
    for j in range(0, size1):
        unique_elements.add(list1[j])
    for j in range(0, size2):
        if list2[j] in unique_elements:
            continue
        else:
            return False
    return True
