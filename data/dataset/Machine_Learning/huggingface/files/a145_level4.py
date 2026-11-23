def octal_To_Decimal(n):
    dec_value = 0
    base = 1
    temp = n
    
    while temp:
        last_digit = temp % 10
        dec_value += last_digit * base
        base *= 8
        temp = int(temp / 10)
    
    return dec_value
