def is_prime(num: int) -> bool:
    """
    Check if a number is prime.

    Parameters:
    num (int): The number to check.

    Returns:
    bool: True if the number is prime, False otherwise.
    """
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def nth_nsw_prime(n: int) -> int:
    """
    Find the nth Newman–Shanks–Williams prime number.

    Parameters:
    n (int): The index of the NSW prime to find.

    Returns:
    int: The nth NSW prime number.

    Raises:
    ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer.")

    # Base cases for NSW numbers
    if n == 0:
        return 1
    if n == 1:
        return 1

    # Initialize NSW numbers
    p0, p1 = 1, 1
    count = 1  # We already have p1 as the first NSW prime

    # Iterate to find the nth NSW prime
    while count < n:
        p_next = 2 * p1 + p0
        p0, p1 = p1, p_next
        if is_prime(p_next):
            count += 1

    return p1


# Test cases
if __name__ == "__main__":
    test_cases = [0, 1, 2, 3, 4, 5]
    for n in test_cases:
        try:
            result = nth_nsw_prime(n)
            print(f"The {n}th NSW prime is: {result}")
        except ValueError as e:
            print(e)
