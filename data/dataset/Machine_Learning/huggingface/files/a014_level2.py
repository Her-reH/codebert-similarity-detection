def is_prime(number):
    if number >= 1:
        for divisor in range(2, number // 2):
            if (number % divisor) == 0:
                return False
            else:
                return True
    else:
        return False
