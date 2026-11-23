def octal_to_decimal(num):
    decimal_value = 0
    power = 0
    while num > 0:
        remainder = num % 10
        decimal_value += remainder * (8 ** power)
        num = num // 10
        power += 1
    return decimal_value
