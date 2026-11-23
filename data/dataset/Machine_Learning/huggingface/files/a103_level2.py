def calculate_max_floor(val_A, val_B, val_N):
    max_x = min(val_B - 1, val_N)
    return (val_A * max_x) // val_B
