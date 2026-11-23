def zigzag(n, k):
    if (k == 0):
        return 0
    if (n == 0 and k == 0):
        return 1
    return zigzag(n - 1, n - k) + zigzag(n, k - 1)
