def find_min_number(numbers, size):  
    count_odd = 0  
    for j in range(size):  
        if (numbers[j] % 2):  
            count_odd += 1  
    if (count_odd % 2):  
        return 1  
    return 2
