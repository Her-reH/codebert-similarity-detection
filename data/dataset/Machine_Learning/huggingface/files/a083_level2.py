def calculate_total(count):  
    x = 3  
    y = 0  
    z = 2  
    if (count == 0):  
        return 3  
    if (count == 1):  
        return 3  
    if (count == 2):  
        return 5  
    total = 5  
    while (count > 2):  
        w = x + y  
        total = total + w  
        x = y  
        y = z  
        z = w  
        count = count - 1  
    return total
