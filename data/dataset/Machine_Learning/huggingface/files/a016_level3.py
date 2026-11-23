from collections import defaultdict

def max_occurrences(nums):
    # Create a dictionary to count occurrences of each number
    dict = defaultdict(int)
    # Iterate through the list and update the count for each number
    for i in nums:
        dict[i] += 1
    # Find the number with the highest occurrence count
    result = max(dict.items(), key=lambda x: x[1])
    # Return the result (number, count)
    return result
