def modify_middle_bits(value):  
    value |= value >> 1  
    value |= value >> 2  
    value |= value >> 4  
    value |= value >> 8  
    value |= value >> 16  
    return (value >> 1) ^ 1  

def flip_middle_bits(number):  
    if number == 1:  
        return 1  
    return number ^ modify_middle_bits(number)
