def calculate_max_volume(total):
    maximum = 0
    for x in range(1, total):
        for y in range(1, total + 1):
            z = total - x - y
            if z > 0:
                maximum = max(maximum, x * y * z)
    return maximum
