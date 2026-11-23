def divisible_by_digits(startnum, endnum):
    # Generate a list of numbers in the range [startnum, endnum]
    # where each number is divisible by all its digits
    return [n for n in range(startnum, endnum + 1) 
            if not any(map(lambda x: int(x) == 0 or n % int(x) != 0, str(n)))]
