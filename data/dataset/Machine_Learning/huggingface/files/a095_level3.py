def discriminant_value(x, y, z):
    # Compute the discriminant using the formula b^2 - 4ac
    discriminant = (y**2) - (4 * x * z)
    
    # Check the nature of the discriminant
    if discriminant > 0:
        # If discriminant is positive, there are two distinct solutions
        return ("Two solutions", discriminant)
    elif discriminant == 0:
        # If discriminant is zero, there is exactly one solution
        return ("One solution", discriminant)
    elif discriminant < 0:
        # If discriminant is negative, there are no real solutions
        return ("No real solution", discriminant)
