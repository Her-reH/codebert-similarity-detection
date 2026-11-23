def is_odd(n):
    # Check if the number is odd using bitwise XOR operation
    if (n ^ 1 == n - 1):
        # If the condition is true, the number is odd
        return True
    else:
        # If the condition is false, the number is even
        return False
