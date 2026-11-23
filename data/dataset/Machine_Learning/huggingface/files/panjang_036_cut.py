from sklearn.ensemble import RandomForestClassifier
import numpy as np
import random
from pathlib import Path
from sklearn.linear_model import LogisticRegression
import math
import sys
import os
import joblib
import matplotlib.pyplot as plt
import json


def convert_string_to_tuple(input_str):
    result = []
    for char in input_str:
        if not char.isspace():
            result.append(char)
    return tuple(result)

def calculate_max_profit(prices, transactions):
    num_days = len(prices)
    profit_table = [[0] * num_days for _ in range(transactions + 1)]
    
    for t in range(1, transactions + 1):
        for d in range(1, num_days):
            max_profit = profit_table[t][d - 1]
            for prev_day in range(d):
                current_profit = prices[d] - prices[prev_day] + profit_table[t - 1][prev_day]
                if current_profit > max_profit:
                    max_profit = current_profit
            profit_table[t][d] = max_profit
    
    return profit_table[transactions][num_days - 1]

import heapq

def find_affordable_items(items, n):
    affordable_items = []
    for item in items:
        if len(affordable_items) < n:
            heapq.heappush(affordable_items, (-item['price'], item))
        else:
            heapq.heappushpop(affordable_items, (-item['price'], item))
    return [item for (_, item) in affordable_items]

import re

def clean_list(items):
    pattern = r'\d'  # Matches any digit
    cleaned = []
    for item in items:
        cleaned.append(re.sub(pattern, '', item))
    return cleaned

def arrange_string(s):
    """
    Sorts the characters in a string in ascending order.
    :param s: The input string to be sorted
    :return: The sorted string
    """
    # Convert the string to a list of characters
    chars = list(s)
    # Use a simple bubble sort to sort the characters
    for i in range(len(chars)):
        for j in range(len(chars) - 1):
            if chars[j] > chars[j + 1]:
                # Swap characters
                chars[j], chars[j + 1] = chars[j + 1], chars[j]
    # Join the sorted characters back into a string
    return ''.join(chars)

def filter_dict(d, threshold):
    filtered = {}
    for key, val in d.items():
        if val >= threshold:
            filtered[key] = val
    return filtered


if __name__ == "__main__":
    pass
