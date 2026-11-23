def sum_of_odd_powers(num):
    k = 0
    total = 0
    for m in range(1, num + 1):
        k = (2 * m - 1)
        total = total + (k ** 5)
    return total
