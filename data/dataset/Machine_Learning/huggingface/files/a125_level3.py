def validity_triangle(a, b, c):
    # Sum of all angles in a triangle
    total = a + b + c
    # Check if the sum equals 180 degrees
    if total == 180:
        # If true, it's a valid triangle
        return True
    else:
        # If false, it's not a valid triangle
        return False
