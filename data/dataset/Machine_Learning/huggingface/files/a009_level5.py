import sys

def find_min_coins(coin_list, num_coins, target_value):
    if target_value == 0:
        return 0
    min_count = sys.maxsize
    i = 0
    while i < num_coins:
        if coin_list[i] <= target_value:
            temp = find_min_coins(coin_list, num_coins, target_value - coin_list[i])
            if temp != sys.maxsize and temp + 1 < min_count:
                min_count = temp + 1
        i += 1
    return min_count
