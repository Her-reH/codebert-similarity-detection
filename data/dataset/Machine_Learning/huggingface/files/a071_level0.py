def bell_number(n: int) -> int:
    """
    Compute the Bell number for a given integer n.

    Parameters:
    n (int): The size of the set.

    Returns:
    int: The Bell number representing the number of ways to partition the set.
    """
    # Handle edge cases
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    if n == 0 or n == 1:
        return 1

    # Create a 2D array to store intermediate results
    bell = [[0] * (n + 1) for _ in range(n + 1)]
    bell[0][0] = 1  # Base case

    # Fill the bell array using the recurrence relation
    for i in range(1, n + 1):
        # Bell(i, 0) is always Bell(i-1, i-1)
        bell[i][0] = bell[i - 1][i - 1]
        for j in range(1, i + 1):
            bell[i][j] = bell[i - 1][j - 1] + bell[i][j - 1]

    # The Bell number for n is bell[n][n]
    return bell[n][n]


# Test cases
if __name__ == "__main__":
    # Test with small values of n
    print(f"Bell(0): {bell_number(0)}")  # Expected: 1
    print(f"Bell(1): {bell_number(1)}")  # Expected: 1
    print(f"Bell(2): {bell_number(2)}")  # Expected: 2
    print(f"Bell(3): {bell_number(3)}")  # Expected: 5
    print(f"Bell(4): {bell_number(4)}")  # Expected: 15
    print(f"Bell(5): {bell_number(5)}")  # Expected: 52

    # Test with a larger value of n
    print(f"Bell(10): {bell_number(10)}")  # Expected: 115975
