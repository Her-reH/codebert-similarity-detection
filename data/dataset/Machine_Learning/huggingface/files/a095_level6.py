def calculate_discriminant(a, b, c):
    """
    Calculate the discriminant of a quadratic equation and determine the nature of its roots.
    :param a: Coefficient of x^2
    :param b: Coefficient of x
    :param c: Constant term
    :return: Tuple containing the nature of roots and the discriminant value
    """
    def compute_discriminant(a, b, c):
        return b**2 - 4*a*c

    disc = compute_discriminant(a, b, c)
    
    if disc > 0:
        return "Two distinct real solutions", disc
    elif disc == 0:
        return "One real solution", disc
    else:
        return "No real solutions", disc
