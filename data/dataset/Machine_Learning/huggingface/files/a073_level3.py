def count_Primes_nums(n):
    # Initialize a counter for prime numbers
    ctr = 0
    # Iterate through all numbers up to n
    for num in range(n):
        # Skip numbers less than or equal to 1 (non-prime)
        if num <= 1:
            continue
        # Check if the number is prime
        for i in range(2, num):
            # If divisible by any number other than 1 and itself, it's not prime
            if (num % i) == 0:
                break
        else:
            # Increment the counter if the number is prime
            ctr += 1
    # Return the total count of prime numbers
    return ctr
