def calculate_Mean_Of_Cubes(num):  
    total = 0  
    for j in range(1, num + 1):  
        total += j * j * j  
    return round(total / num, 6)
