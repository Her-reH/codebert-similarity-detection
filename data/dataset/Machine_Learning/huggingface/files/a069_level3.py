def dif_Square(n):
    # Check if the number does not satisfy the condition for being a difference of squares
    if (n % 4 != 2):
        # Return True if the condition is not met
        return True
    # Otherwise, return False
    return False
