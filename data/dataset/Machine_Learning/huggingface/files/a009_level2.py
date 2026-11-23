import sys

def find_min_coins(coin_values, num_coins, target_value): 
    if (target_value == 0): 
        return 0
    min_result = sys.maxsize 
    for i in range(0, num_coins): 
        if (coin_values[i] <= target_value): 
            temp_result = find_min_coins(coin_values, num_coins, target_value - coin_values[i]) 
            if (temp_result != sys.maxsize and temp_result + 1 < min_result): 
                min_result = temp_result + 1  
    return min_result
