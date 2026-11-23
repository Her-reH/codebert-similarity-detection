def calculate_factors(num):  
    value = num  
    factor_count = 0  
    divisor = 2  
    while((divisor * divisor) <= value):  
        exponent = 0  
        while (num % divisor == 0):  
            num /= divisor  
            exponent += 1  
        temp_sum = 0  
        increment = 1  
        while((temp_sum + increment) <= exponent):  
            temp_sum += increment  
            factor_count += 1  
            increment += 1  
        divisor += 1  
    if (num != 1):  
        factor_count += 1  
    return factor_count
