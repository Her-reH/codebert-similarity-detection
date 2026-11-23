def discriminant_value(x, y, z):
    # Calculate the discriminant
    discriminant = (y ** 2) - (4 * x * z)
    
    # Determine the nature of the solutions
    if discriminant < 0:
        return ("no real solution", discriminant)
    elif discriminant == 0:
        return ("one solution", discriminant)
    else:
        return ("Two solutions", discriminant)
