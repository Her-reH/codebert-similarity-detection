def prime_num(num):
    # Check if the number is greater than or equal to 1
    if num >= 1:
        # Iterate through numbers from 2 to half of the input number
        for i in range(2, num // 2):
            # If the number is divisible by any value in the range, it's not prime
            if (num % i) == 0:
                return False
            else:
                # If no divisors are found, it's a prime number
                return True
    else:
        # Numbers less than 1 are not prime
        return False
