from sklearn.linear_model import LogisticRegression
from pathlib import Path
import random
from sklearn.ensemble import RandomForestClassifier
import json
import sys
import numpy as np
import matplotlib.pyplot as plt
import os
import joblib
import math


def convert_string_to_tuple(input_str):
    output_tuple = tuple(char for char in input_str if not char.isspace())
    return output_tuple

def calculate_max_profit(prices, transactions):
    days = len(prices)
    profit_matrix = [[None for day in range(days)] for trans in range(transactions + 1)]
    for trans in range(transactions + 1):
        for day in range(days):
            if trans == 0 or day == 0:
                profit_matrix[trans][day] = 0
            else:
                current_max = 0
                for prev_day in range(day):
                    current_profit = prices[day] - prices[prev_day] + profit_matrix[trans - 1][prev_day]
                    if current_max < current_profit:
                        current_max = current_profit
                profit_matrix[trans][day] = max(profit_matrix[trans][day - 1], current_max)
    return profit_matrix[transactions][days - 1]

import heapq

def find_affordable_products(products, count):
    affordable_products = heapq.nsmallest(count, products, key=lambda item: item['price'])
    return affordable_products

import re  

def strip_numbers(items):  
    regex = '[0-9]'  
    items = [re.sub(regex, '', item) for item in items]  
    return items

def arrange_String(input_str):
    input_str = ''.join(sorted(input_str))
    return input_str

def filter_dictionary(data, threshold):
    filtered = {k: v for (k, v) in data.items() if v >= threshold}
    return filtered

def maximum_subsequence_sum(sequence):
    length = len(sequence)
    if length == 1:
        return sequence[0]
    dp = [None] * length
    dp[0] = sequence[0]
    dp[1] = max(sequence[0], sequence[1])
    for idx in range(2, length):
        dp[idx] = max(dp[idx - 1], dp[idx - 2] + sequence[idx])
        dp[idx] = max(dp[idx], sequence[idx])
    return dp[length - 1]

def initial_Number(num):  
    while num >= 10:  
        num = num / 10  
    return int(num)

def find_lcs(seq1, seq2, len1, len2):
    if len1 == 0 or len2 == 0:
        return 0
    elif seq1[len1 - 1] == seq2[len2 - 1]:
        return 1 + find_lcs(seq1, seq2, len1 - 1, len2 - 1)
    else:
        return max(find_lcs(seq1, seq2, len1, len2 - 1), find_lcs(seq1, seq2, len1 - 1, len2))

def check_modular_sum(elements, count, modulus): 
    if (count > modulus): 
        return True
    dp = [False for i in range(modulus)] 
    for i in range(count): 
        if (dp[0]): 
            return True
        temp = [False for i in range(modulus)] 
        for j in range(modulus): 
            if (dp[j] == True): 
                if (dp[(j + elements[i]) % modulus] == False): 
                    temp[(j + elements[i]) % modulus] = True
        for j in range(modulus): 
            if (temp[j]): 
                dp[j] = True
        dp[elements[i] % modulus] = True
    return dp[0]


if __name__ == "__main__":
    pass
