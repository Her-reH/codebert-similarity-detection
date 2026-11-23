def count_primes(n: int) -> int:
    """
    Count the number of prime numbers less than a given non-negative number n.

    Parameters:
    n (int): A non-negative integer.

    Returns:
    int: The number of primes less than n.
    """
    # Edge case: If n is less than or equal to 2, there are no primes less than n
    if n <= 2:
        return 0

    # Initialize a boolean list to track prime numbers
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not primes

    # Sieve of Eratosthenes algorithm to mark non-prime numbers
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            # Mark multiples of i as non-prime
            for j in range(i * i, n, i):
                is_prime[j] = False

    # Count the number of True values in is_prime
    return sum(is_prime)

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        0,  # Edge case: No primes less than 0
        1,  # Edge case: No primes less than 1
        2,  # Edge case: No primes less than 2
        10, # Primes less than 10: 2, 3, 5, 7
        20, # Primes less than 20: 2, 3, 5, 7, 11, 13, 17, 19
        50  # Primes less than 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47
    ]

    for test in test_cases:
        result = count_primes(test)
        print(f"Number of primes less than {test}: {result}")
