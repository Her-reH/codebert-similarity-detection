def maximum_floor_value(A, B, N):
    # Calculate the maximum value of floor((A * x) / B) for x <= min(B - 1, N)
    max_x = N if N < B else B - 1
    return (A * max_x) // B
