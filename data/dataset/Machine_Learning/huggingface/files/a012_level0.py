def is_prime(num: int) -> bool:
    """
    Check if a number is prime.

    Parameters:
    num (int): The number to check.

    Returns:
    bool: True if the number is prime, False otherwise.
    """
    if num < 2:
        return False  # Numbers less than 2 are not prime
    for i in range(2, int(num**0.5) + 1):  # Check divisors up to the square root
        if num % i == 0:
            return False  # If divisible, it's not prime
    return True  # If no divisors found, it's prime

def sum_of_primes(n: int) -> int:
    """
    Calculate the sum of all prime numbers between 1 and n.

    Parameters:
    n (int): The upper limit (inclusive).

    Returns:
    int: The sum of prime numbers.
    """
    if n < 2:
        return 0  # No primes below 2

    prime_sum = 0
    for num in range(2, n + 1):  # Iterate from 2 to n
        if is_prime(num):
            prime_sum += num  # Add prime numbers to the sum
    return prime_sum

# Example usage
if __name__ == "__main__":
    test_cases = [
        10,  # Small number
        1,   # Edge case: no primes
        2,   # Edge case: only one prime
        50,  # Medium number
        100  # Larger number
    ]

    for n in test_cases:
        result = sum_of_primes(n)
        print(f"Sum of primes up to {n}: {result}")
