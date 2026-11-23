def catalan(n):
    if n < 2:
        return 1
    total = 0
    i = 0
    while i < n:
        total += catalan(i) * catalan(n - i - 1)
        i += 1
    return total
