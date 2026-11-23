def compute_catalan(n):
    if n <= 1:
        return 1
    total = 0
    for j in range(n):
        total += compute_catalan(j) * compute_catalan(n - j - 1)
    return total
