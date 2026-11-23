def calculate_max_volume(total_sum):  
    highest_volume = 0  
    for x in range(1, total_sum):  
        for y in range(1, total_sum + 1):  
            z = total_sum - x - y  
            highest_volume = max(highest_volume, x * y * z)  
    return highest_volume
