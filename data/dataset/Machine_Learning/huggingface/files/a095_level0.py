def calculate_discriminant(a, b, c):
    """
    Calculate the discriminant of a quadratic equation.

    Parameters:
    a (float): Coefficient of x^2
    b (float): Coefficient of x
    c (float): Constant term

    Returns:
    float: The discriminant value
    """
    # Ensure that 'a' is not zero to avoid division by zero in quadratic equations
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for a quadratic equation.")

    # Calculate the discriminant using the formula D = b^2 - 4ac
    discriminant = (b ** 2) - (4 * a * c)
    
    return discriminant


def main():
    # Example coefficients for the quadratic equation
    a = 1
    b = 5
    c = 6
    
    try:
        # Calculate the discriminant
        result = calculate_discriminant(a, b, c)
        print(f"The discriminant for the equation {a}x^2 + {b}x + {c} is: {result}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
