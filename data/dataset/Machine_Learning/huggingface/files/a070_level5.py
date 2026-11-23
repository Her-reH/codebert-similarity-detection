def split_array(arr, n, k):
    first_part = arr[:k]
    second_part = arr[k:]
    return second_part + first_part
