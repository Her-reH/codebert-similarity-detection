def split_Arr(a, n, k):
    # Extract the first k elements
    first_part = a[:k]
    # Extract the remaining elements and concatenate with the first part
    rearranged = a[k:] + first_part
    return rearranged
