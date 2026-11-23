def count_distinct_prime_factors(n: int) -> int:
    """
    Count the number of distinct prime factors of a given number.

    Parameters:
    n (int): The number to factorize.

    Returns:
    int: The count of distinct prime factors.
    """
    # Handle invalid inputs
    if n < 2:
        return 0

    distinct_factors = set()  # Use a set to store unique prime factors

    # Check for divisibility by 2 separately
    while n % 2 == 0:
        distinct_factors.add(2)
        n //= 2

    # Check for odd factors from 3 to sqrt(n)
    i = 3
    while i * i <= n:
        while n % i == 0:
            distinct_factors.add(i)
            n //= i
        i += 2

    # If n is still greater than 2, it must be a prime factor
    if n > 2:
        distinct_factors.add(n)

    return len(distinct_factors)


# Test cases
if __name__ == "__main__":
    test_cases = [
        1,          # No prime factors
        2,          # Prime number
        12,         # 2² × 3¹ → 2 distinct factors
        315,        # 3² × 5¹ × 7¹ → 3 distinct factors
        100,        # 2² × 5² → 2 distinct factors
        17,         # Prime number
        0,          # Invalid input
        -10,        # Invalid input
    ]

    for num in test_cases:
        result = count_distinct_prime_factors(num)
        print(f"Number: {num}, Distinct Prime Factors: {result}")
