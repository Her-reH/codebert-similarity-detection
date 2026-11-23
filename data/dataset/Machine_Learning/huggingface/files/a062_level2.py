def numbers_divisible_by_digits(start, end):
    return [num for num in range(start, end + 1) 
            if not any(map(lambda digit: int(digit) == 0 or num % int(digit) != 0, str(num)))]
