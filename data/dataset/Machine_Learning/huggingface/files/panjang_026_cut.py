from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib
import json
import sys
import math
import os
import pandas as pd
from sklearn.pipeline import Pipeline


def calculate_digit_sum(number):
    if number == 0:
        return 0
    else:
        return number % 10 + calculate_digit_sum(int(number / 10))

def get_kth_element(array1, array2, len1, len2, kth):
    merged = [0] * (len1 + len2)
    idx1 = 0
    idx2 = 0
    pos = 0
    while (idx1 < len1 and idx2 < len2):
        if (array1[idx1] < array2[idx2]):
            merged[pos] = array1[idx1]
            idx1 += 1
        else:
            merged[pos] = array2[idx2]
            idx2 += 1
        pos += 1
    while (idx1 < len1):
        merged[pos] = array1[idx1]
        pos += 1
        idx1 += 1
    while (idx2 < len2):
        merged[pos] = array2[idx2]
        pos += 1
        idx2 += 1
    return merged[kth - 1]

def calculate_arc_length(diameter, angle):
    pi_value = 22 / 7
    if angle >= 360:
        return None
    length_of_arc = (pi_value * diameter) * (angle / 360)
    return length_of_arc

def size_of_final_word(text):  
    count = 0  
    trimmed_text = text.strip()  
    for char in range(len(trimmed_text)):  
        if trimmed_text[char] == " ":  
            count = 0  
        else:  
            count += 1  
    return count

def check_unique_elements(elements, size):
    unique_set = set(elements)
    if len(unique_set) == 1:
        return 'YES'
    else:
        return 'NO'

def combine(list1, list2):
    merged_list = []
    while len(list1) != 0 and len(list2) != 0:
        if list1[0] < list2[0]:
            merged_list.append(list1[0])
            list1.remove(list1[0])
        else:
            merged_list.append(list2[0])
            list2.remove(list2[0])
    if len(list1) == 0:
        merged_list += list2
    else:
        merged_list += list1
    return merged_list

def sort_merge(arr):
    if len(arr) == 0 or len(arr) == 1:
        return arr
    else:
        mid = len(arr) // 2
        left = sort_merge(arr[:mid])
        right = sort_merge(arr[mid:])
        return combine(left, right)

def check_uniform_characters(string):

    length = len(string)

    for index in range(1, length):

        if string[index] != string[0]:

            return False

    return True


if __name__ == "__main__":
    pass
