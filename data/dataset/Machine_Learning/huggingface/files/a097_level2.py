def dnf_sort(array, length):
    start = 0
    middle = 0
    end = length - 1
    while middle <= end:
        if array[middle] == 0:
            array[start], array[middle] = array[middle], array[start]
            start += 1
            middle += 1
        elif array[middle] == 1:
            middle += 1
        else:
            array[middle], array[end] = array[end], array[middle]
            end -= 1
    return array
