def sum_of_primes(n):
    is_prime = [True] * (n + 1)
    current = 2
    while current * current <= n:
        if is_prime[current]:
            multiple = current * 2
            while multiple <= n:
                is_prime[multiple] = False
                multiple += current
        current += 1
    total = 0
    for num in range(2, n + 1):
        if is_prime[num]:
            total += num
    return total
