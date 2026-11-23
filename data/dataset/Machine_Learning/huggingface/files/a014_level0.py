def is_prime(n: int) -> bool:
    """
    Check if a given integer is a prime number.

    Parameters:
    n (int): The integer to check.

    Returns:
    bool: True if the number is prime, False otherwise.
    """
    # Handle edge cases: numbers less than 2 are not prime
    if n < 2:
        return False

    # Handle small primes (2 and 3)
    if n <= 3:
        return True

    # Eliminate multiples of 2 and 3 for efficiency
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Check divisibility for numbers of the form 6k ± 1
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6

    return True


# Test cases to verify the function
if __name__ == "__main__":
    test_cases = [
        2,  # Smallest prime
        3,  # Prime
        4,  # Not prime
        17, # Prime
        25, # Not prime
        1,  # Not prime
        0,  # Not prime
        -5, # Not prime
        29, # Prime
        49  # Not prime
    ]

    for num in test_cases:
        result = is_prime(num)
        print(f"Is {num} a prime number? {result}")
