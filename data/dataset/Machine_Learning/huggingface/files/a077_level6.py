def count_subsequences(arr, target):
    """
    Count the number of subsequences in the array whose product is less than or equal to the target.
    :param arr: The input array of integers
    :param target: The target product value
    :return: The number of valid subsequences
    """
    n = len(arr)
    # Initialize a 1D DP array to store the count of subsequences
    dp = [0] * (target + 1)
    dp[1] = 1  # Base case: empty subsequence

    for num in arr:
        if num <= 0:
            continue  # Skip non-positive numbers
        # Iterate backwards to avoid overwriting DP values
        for i in range(target, num - 1, -1):
            dp[i] += dp[i // num]

    return dp[target]
