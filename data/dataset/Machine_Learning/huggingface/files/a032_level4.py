def is_odd(n):
    # Reordered logic to check if a number is odd
    result = n ^ 1
    if result == n - 1:
        return True
    else:
        return False
