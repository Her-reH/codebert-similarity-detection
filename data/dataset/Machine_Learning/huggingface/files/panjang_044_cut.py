from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
import pandas as pd
import numpy as np
import json
from sklearn.preprocessing import StandardScaler
import os


def find_pair(a, b):
    return (a, 2 * a) if 2 * a <= b else -1

def sort_sublists(input_list):
    result = []
    for sublist in input_list:
        sorted_sublist = sorted(sublist, key=lambda x: x[0])
        result.append(sorted_sublist)
    return result

def unpack_nested_tuple(nested_tuple):
    for item in nested_tuple:
        if isinstance(item, tuple):
            yield from unpack_nested_tuple(item)
        else:
            yield item

def calculate_element_frequency(nested_tuple):
    frequency_map = {}
    for element in unpack_nested_tuple(nested_tuple):
        frequency_map[element] = frequency_map.get(element, 0) + 1
    return frequency_map

def find_maximum_increasing_sum_subsequence(length, sequence, current_index, target_index):
    dynamic_programming = [[0] * length for _ in range(length)]
    
    for current in range(length):
        if sequence[current] > sequence[0]:
            dynamic_programming[0][current] = sequence[current] + sequence[0]
        else:
            dynamic_programming[0][current] = sequence[current]

    for current in range(1, length):
        for next_index in range(length):
            if sequence[next_index] > sequence[current] and next_index > current:
                if dynamic_programming[current - 1][current] + sequence[next_index] > dynamic_programming[current - 1][next_index]:
                    dynamic_programming[current][next_index] = dynamic_programming[current - 1][current] + sequence[next_index]
                else:
                    dynamic_programming[current][next_index] = dynamic_programming[current - 1][next_index]
            else:
                dynamic_programming[current][next_index] = dynamic_programming[current - 1][next_index]

    return dynamic_programming[current_index][target_index]


if __name__ == "__main__":
    pass
