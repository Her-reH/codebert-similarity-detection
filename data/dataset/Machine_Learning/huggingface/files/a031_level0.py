def count_coin_change(amount, coins):
    """
    Count the number of ways to make change for a given amount using the provided coin denominations.

    Parameters:
    amount (int): The total amount of money to make change for.
    coins (list): A list of coin denominations available.

    Returns:
    int: The number of different ways to make change for the amount.
    """
    
    # Create a list to store the number of ways to make change for each amount
    # Initialize it with zeros, and set the first element (0) to 1, as there is one way to make zero amount
    ways = [0] * (amount + 1)
    ways[0] = 1  # There is one way to make zero amount: use no coins
    
    # Loop through each coin in the list of coins
    for coin in coins:
        # Update the ways list for all amounts from the coin value to the target amount
        for i in range(coin, amount + 1):
            ways[i] += ways[i - coin]
            # This means that the number of ways to make change for the amount i
            # is increased by the number of ways to make change for the amount (i - coin)

    return ways[amount]  # The last element contains the total ways to make change for the given amount


def main():
    # Example usage of the count_coin_change function
    amount = 5  # The amount we want to make change for
    coins = [1, 2, 5]  # The denominations of coins available
    
    # Call the function and print the result
    result = count_coin_change(amount, coins)
    print(f"There are {result} ways to make change for {amount} using {coins}.")

if __name__ == "__main__":
    main()
