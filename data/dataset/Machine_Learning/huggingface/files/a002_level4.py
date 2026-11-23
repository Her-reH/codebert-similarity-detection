def odd_Num_Sum(n):
    sm = 0
    j = 0
    for i in range(1, n + 1):
        j = (2 * i - 1)
        sm += (j ** 5)
    return sm
