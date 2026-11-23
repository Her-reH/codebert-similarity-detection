def max_periodic_function_value(A, B, C, D):
    """
    Calculate the maximum possible value of the periodic function:
    f(x) = A * sin(B * x + C) + D
    
    Parameters:
    A (float): Amplitude of the sine function.
    B (float): Frequency factor (not directly used in max calculation).
    C (float): Phase shift (not directly used in max calculation).
    D (float): Vertical shift.
    
    Returns:
    float: Maximum value of the periodic function.
    """
    
    # The maximum value of the function occurs when sin(B * x + C) is 1
    # Therefore, the maximum value of the function is A + D
    max_value = A + D
    
    return max_value


def main():
    # Example parameters for the function
    A = 3.0  # Amplitude
    B = 2.0  # Frequency - not used in max calculation
    C = 0.5  # Phase shift - not used in max calculation
    D = 1.0  # Vertical shift
    
    # Calculate the maximum value
    max_value = max_periodic_function_value(A, B, C, D)
    
    print(f"The maximum possible value of the periodic function is: {max_value}")


if __name__ == "__main__":
    main()
