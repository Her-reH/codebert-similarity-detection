def sum_of_primes(limit):
    """
    Calculate the sum of all prime numbers up to a given limit using the Sieve of Eratosthenes algorithm.
    :param limit: The upper bound for finding prime numbers
    :return: The sum of all prime numbers up to the limit
    """
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    prime_sum = 0
    for number in range(2, limit + 1):
        if is_prime(number):
            prime_sum += number
    return prime_sum
