def calculate_discriminant(a, b, c):
    discriminant = (b ** 2) - (4 * a * c)
    if discriminant < 0:
        return "no real solution", discriminant
    elif discriminant == 0:
        return "one solution", discriminant
    else:
        return "two solutions", discriminant
