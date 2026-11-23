def count_prime_numbers(n):
    prime_count = 0
    for num in range(2, n):  # Start from 2 since 0 and 1 are not primes
        is_prime = True
        i = 2
        while i * i <= num:  # Optimized loop to check divisibility
            if num % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            prime_count += 1
    return prime_count
