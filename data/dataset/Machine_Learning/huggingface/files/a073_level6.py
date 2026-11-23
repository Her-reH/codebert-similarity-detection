def count_prime_numbers(limit):
    """
    Count the number of prime numbers up to a given limit using the Sieve of Eratosthenes algorithm.
    :param limit: The upper limit to count primes up to
    :return: The count of prime numbers
    """
    if limit < 2:
        return 0
    
    sieve = [True] * (limit)
    sieve[0] = sieve[1] = False
    
    for num in range(2, int(limit ** 0.5) + 1):
        if sieve[num]:
            sieve[num*num : limit : num] = [False] * len(sieve[num*num : limit : num])
    
    return sum(sieve)
