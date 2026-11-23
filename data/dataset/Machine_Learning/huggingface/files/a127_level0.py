def has_31_days(month: int) -> bool:
    """
    Check if the given month number contains 31 days.

    Parameters:
    month (int): The month number (1-12).

    Returns:
    bool: True if the month has 31 days, False otherwise.
    """
    # Validate input: month must be between 1 and 12
    if not 1 <= month <= 12:
        raise ValueError("Month number must be between 1 and 12.")

    # List of months with 31 days
    months_with_31_days = {1, 3, 5, 7, 8, 10, 12}

    # Check if the given month is in the set
    return month in months_with_31_days

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        1,  # January (31 days)
        2,  # February (28/29 days)
        4,  # April (30 days)
        7,  # July (31 days)
        12, # December (31 days)
        13, # Invalid month
        0   # Invalid month
    ]

    for month in test_cases:
        try:
            result = has_31_days(month)
            print(f"Month {month} has 31 days: {result}")
        except ValueError as e:
            print(f"Error for month {month}: {e}")
