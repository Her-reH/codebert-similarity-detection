import sys

def min_coins(coins, m, V):
    # Base case: if the target value is 0, no coins are needed
    if V == 0:
        return 0

    # Initialize the result to the maximum possible value
    res = sys.maxsize

    # Iterate through all coin denominations
    for i in range(m):
        # Check if the current coin can be used
        if coins[i] <= V:
            # Recursively calculate the minimum coins for the remaining value
            sub_res = min_coins(coins, m, V - coins[i])

            # Update the result if a better solution is found
            if sub_res != sys.maxsize and sub_res + 1 < res:
                res = sub_res + 1

    # Return the final result
    return res
