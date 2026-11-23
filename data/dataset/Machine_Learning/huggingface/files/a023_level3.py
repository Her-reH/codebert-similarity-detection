import math  

def is_polite(n):  
    # Increment the input number by 1  
    n = n + 1  
    # Calculate and return the polite number using logarithmic operations  
    return (int)(n + (math.log((n + math.log(n, 2)), 2)))
