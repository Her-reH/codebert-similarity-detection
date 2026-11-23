def convert_binary_to_decimal(binary_num):
    original_binary = binary_num
    decimal_value, power, temp = 0, 0, 0
    while(binary_num != 0):
        remainder = binary_num % 10
        decimal_value = decimal_value + remainder * pow(2, power)
        binary_num = binary_num // 10
        power += 1
    return decimal_value
