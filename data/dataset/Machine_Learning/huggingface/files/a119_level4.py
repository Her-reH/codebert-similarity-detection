def find_Nth_Digit(p, q, N):
    res = 0  # Initialize result variable
    while N > 0:
        p *= 10  # Multiply p by 10
        res = p // q  # Calculate the quotient
        p %= q  # Update p with the remainder
        N -= 1  # Decrement N
    return res
