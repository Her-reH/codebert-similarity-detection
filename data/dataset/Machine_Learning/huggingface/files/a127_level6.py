def is_month_with_31_days(month):
    """
    Check if the given month has 31 days.
    :param month: The month number (1-12)
    :return: True if the month has 31 days, otherwise False
    """
    months_with_31 = {1, 3, 5, 7, 8, 10, 12}
    return month in months_with_31
