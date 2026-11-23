def check_monthnumb_number(monthnum2):
    # Check if the month number has 31 days
    if(monthnum2==1 or monthnum2==3 or monthnum2==5 or monthnum2==7 or monthnum2==8 or monthnum2==10 or monthnum2==12):
        # Return True if the month has 31 days
        return True
    else:
        # Return False for months with fewer than 31 days
        return False
