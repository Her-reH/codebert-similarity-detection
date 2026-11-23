def floor_Max(A, B, N):
    # Determine the maximum value for x
    x = min(N, B - 1)
    # Calculate and return the floor of (A * x) / B
    return (A * x) // B
