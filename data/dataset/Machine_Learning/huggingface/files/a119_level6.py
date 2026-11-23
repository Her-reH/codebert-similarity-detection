def find_Nth_Digit(p, q, N):
    """
    Find the Nth digit in the decimal representation of p divided by q.
    :param p: Numerator
    :param q: Denominator
    :param N: The position of the digit to find
    :return: The Nth digit
    """
    # Calculate the decimal representation of p / q up to N digits
    decimal_representation = str(p / q).split('.')[1]
    
    # Ensure the decimal representation has enough digits
    if len(decimal_representation) < N:
        return 0  # If not enough digits, return 0
    
    # Return the Nth digit
    return int(decimal_representation[N - 1])
