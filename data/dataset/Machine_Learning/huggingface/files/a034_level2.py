def calculate_remainder(numbers, length, divisor):  
    product = 1  
    for index in range(length):  
        product = (product * (numbers[index] % divisor)) % divisor  
    return product % divisor
