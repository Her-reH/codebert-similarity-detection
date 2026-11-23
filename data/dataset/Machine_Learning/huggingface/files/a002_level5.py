def sum_of_odd_powers(n):
    total = 0
    i = 1
    while i <= n:
        odd_num = 2 * i - 1
        total += odd_num ** 5
        i += 1
    return total
