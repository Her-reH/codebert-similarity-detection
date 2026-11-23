def divisible_by_digits(startnum, endnum):
    result = []
    for n in range(startnum, endnum + 1):
        is_divisible = True
        for digit in str(n):
            if int(digit) == 0 or n % int(digit) != 0:
                is_divisible = False
                break
        if is_divisible:
            result.append(n)
    return result
