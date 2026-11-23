def check_Equality(list1, list2, size1, size2):
    if (size1 != size2):
        return False
    list1.sort()
    list2.sort()
    for index in range(0, size1 - 1):
        if (list1[index] != list2[index]):
            return False
    return True
