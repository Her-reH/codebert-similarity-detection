def dnf_sort(array, length):
    left = 0
    current = 0
    right = length - 1

    while current <= right:
        if array[current] == 0:
            array[left], array[current] = array[current], array[left]
            left += 1
            current += 1
        elif array[current] == 1:
            current += 1
        else:
            array[current], array[right] = array[right], array[current]
            right -= 1

    return array
