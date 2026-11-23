def calculate_Average_Cube(n):
    total = 0
    i = 1
    while i <= n:
        total += i ** 3
        i += 1
    return round(total / n, 6)
