def check_equilateral(x, y, z):
    # This function checks if all three sides are equal
    # x, y, z: lengths of the sides
    # Returns: True if all sides are equal, otherwise False
    if x == y == z:
        # If all sides are equal, it's an equilateral triangle
        return True
    else:
        # If sides are not equal, it's not an equilateral triangle
        return False
