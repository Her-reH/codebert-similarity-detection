def sequence(n):
    # Check if n is 1 or 2, return 1 as base case
    if n == 1 or n == 2:
        return 1
    else:
        # Recursively compute the sequence using nested calls
        return sequence(sequence(n - 1)) + sequence(n - sequence(n - 1))
