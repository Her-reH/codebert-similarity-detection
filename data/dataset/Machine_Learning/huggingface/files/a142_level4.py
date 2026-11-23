def find_Sum(arr, n):
    # Create a list of elements that appear more than once
    duplicates = [x for x in arr if arr.count(x) > 1]
    # Calculate the sum of the duplicates
    total = sum(duplicates)
    return total
