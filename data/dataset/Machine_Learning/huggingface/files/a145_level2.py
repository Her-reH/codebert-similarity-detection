def convert_octal_to_decimal(octal_num):
    number = octal_num
    decimal_value = 0
    multiplier = 1
    temp_num = number
    while temp_num:
        last_digit = temp_num % 10
        temp_num = int(temp_num / 10)
        decimal_value += last_digit * multiplier
        multiplier = multiplier * 8
    return decimal_value
