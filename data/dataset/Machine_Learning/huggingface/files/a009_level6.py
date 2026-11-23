def find_min_coins(coin_list, total_value):
    """
    Calculate the minimum number of coins required to make up a given value.
    :param coin_list: List of available coin denominations
    :param total_value: The target value to achieve
    :return: Minimum number of coins required
    """
    # Initialize a list to store the minimum coins for each value up to total_value
    dp = [float('inf')] * (total_value + 1)
    dp[0] = 0  # Base case: 0 coins are needed for value 0

    # Iterate through all values from 1 to total_value
    for value in range(1, total_value + 1):
        # Check each coin denomination
        for coin in coin_list:
            if coin <= value:
                # Update the minimum number of coins for the current value
                dp[value] = min(dp[value], dp[value - coin] + 1)

    # Return the result for the total_value
    return dp[total_value] if dp[total_value] != float('inf') else -1
