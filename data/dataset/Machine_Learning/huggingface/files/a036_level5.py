def Find_Min_Length(lst):
    minLength = float('inf')  # Initialize with a large value
    for item in lst:
        if len(item) < minLength:
            minLength = len(item)
    return minLength
