def divisible_by_digits(startnum, endnum):
    result = []
    for number in range(startnum, endnum + 1):
        is_divisible = True
        for digit in str(number):
            if int(digit) == 0 or number % int(digit) != 0:
                is_divisible = False
                break
        if is_divisible:
            result.append(number)
    return result
