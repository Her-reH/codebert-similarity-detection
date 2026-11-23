def calculate_discriminant(a, b, c):
    delta = (b**2) - (4*a*c)
    if delta > 0:
        return ("Two solutions", delta)
    elif delta == 0:
        return ("One solution", delta)
    elif delta < 0:
        return ("No real solution", delta)
