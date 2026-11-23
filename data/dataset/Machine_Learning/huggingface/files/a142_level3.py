def find_Sum(arr, n):
    # Calculate the sum of elements that appear more than once in the array
    return sum([x for x in arr if arr.count(x) > 1])
