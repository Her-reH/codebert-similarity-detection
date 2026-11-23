def split_Arr(a, n, k):
    # Extract the first k elements from the array
    b = a[:k]
    # Combine the remaining elements with the extracted ones
    return (a[k::] + b[::])
