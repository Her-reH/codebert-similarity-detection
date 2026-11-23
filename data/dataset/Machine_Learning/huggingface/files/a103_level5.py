def maximum_floor_value(A, B, N):
    max_x = N if N < B else B - 1
    return (A * max_x) // B
