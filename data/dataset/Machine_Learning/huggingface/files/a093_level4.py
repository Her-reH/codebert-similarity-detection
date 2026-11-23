def find_Average_Of_Cube(n):
    total_sum = 0
    for num in range(1, n + 1):
        cube = num * num * num
        total_sum += cube
    average = total_sum / n
    return round(average, 6)
