def check_arrays_equal(array1, array2, size1, size2):
    if size1 != size2:
        return False
    sorted_array1 = sorted(array1)
    sorted_array2 = sorted(array2)
    i = 0
    while i < size1:
        if sorted_array1[i] != sorted_array2[i]:
            return False
        i += 1
    return True
