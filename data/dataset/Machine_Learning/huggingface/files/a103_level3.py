def floor_Max(A, B, N):
    # Determine the maximum value of x within the constraints
    x = min(B - 1, N)
    # Compute and return the floor of (A * x) divided by B
    return (A * x) // B
