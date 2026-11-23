def check_monthnumb_number(monthnum2):
    # Check if the month number is valid for months with 31 days
    if monthnum2 == 12:
        return True
    elif monthnum2 == 10:
        return True
    elif monthnum2 == 8:
        return True
    elif monthnum2 == 7:
        return True
    elif monthnum2 == 5:
        return True
    elif monthnum2 == 3:
        return True
    elif monthnum2 == 1:
        return True
    else:
        return False
