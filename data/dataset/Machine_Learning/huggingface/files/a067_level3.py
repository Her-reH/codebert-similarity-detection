import math

def sum_gp(a, n, r):
    # Computes the sum of a geometric progression
    # a: first term, n: number of terms, r: common ratio
    total = (a * (1 - math.pow(r, n))) / (1 - r)
    return total
