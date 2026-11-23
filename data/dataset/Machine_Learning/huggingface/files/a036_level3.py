def Find_Min_Length(lst):  
    # Determine the smallest length among all elements in the list
    minLength = min(len(x) for x in lst )  
    # Return the minimum length found
    return minLength
