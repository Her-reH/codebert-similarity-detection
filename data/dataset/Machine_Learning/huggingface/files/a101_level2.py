def check_Even_Product(numbers, size): 
    for index in range(0, size): 
        if ((numbers[index] & 1) == 0): 
            return True
    return False
