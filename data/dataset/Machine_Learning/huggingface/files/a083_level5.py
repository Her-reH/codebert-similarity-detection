def calculate_sum(n):
    a, b, c = 3, 0, 2
    if n <= 2:
        return [3, 3, 5][n]
    total = 5
    for _ in range(3, n + 1):
        d = a + b
        total += d
        a, b, c = b, c, d
    return total
