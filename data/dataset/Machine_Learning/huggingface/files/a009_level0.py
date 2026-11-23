def min_coins(coins: list, value: int) -> int:
    """
    Find the minimum number of coins required to make a given value.

    Parameters:
    coins (list): A list of coin denominations (e.g., [1, 5, 10, 25]).
    value (int): The target value to make using the coins.

    Returns:
    int: The minimum number of coins required, or -1 if it's not possible.
    """
    # Sort coins in descending order for the greedy approach
    coins.sort(reverse=True)

    # Initialize the count of coins
    count = 0

    # Iterate through each coin denomination
    for coin in coins:
        # Use as many of the current coin as possible
        if value >= coin:
            num_coins = value // coin
            count += num_coins
            value -= num_coins * coin

        # If the value is reduced to 0, return the count
        if value == 0:
            return count

    # If the value cannot be made with the given coins, return -1
    return -1

# Example usage
if __name__ == "__main__":
    # Standard US coin denominations
    coins = [1, 5, 10, 25]
    
    # Test cases
    test_values = [30, 17, 0, 99, 3]
    
    for value in test_values:
        result = min_coins(coins, value)
        print(f"Value: {value}, Minimum coins required: {result}")
