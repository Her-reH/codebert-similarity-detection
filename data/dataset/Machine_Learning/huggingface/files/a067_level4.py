import math

def sum_gp(a, n, r):
    numerator = a * (1 - math.pow(r, n))
    denominator = 1 - r
    total = numerator / denominator
    return total
