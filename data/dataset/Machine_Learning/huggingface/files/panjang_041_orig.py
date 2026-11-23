import matplotlib.pyplot as plt
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import random
import joblib
from collections import Counter
import os
import pandas as pd
import math
from sklearn.ensemble import RandomForestClassifier


def two_unique_nums(nums):


  return [i for i in nums if nums.count(i)==1]

def smallest_Divisor(n): 


    if (n % 2 == 0): 


        return 2; 


    i = 3;  


    while (i*i <= n): 


        if (n % i == 0): 


            return i; 


        i += 2; 


    return n;

def count_char_position(str1): 


    count_chars = 0


    for i in range(len(str1)):


        if ((i == ord(str1[i]) - ord('A')) or 


            (i == ord(str1[i]) - ord('a'))): 


            count_chars += 1


    return count_chars

import math  


def fourth_Power_Sum(n): 


    sum = 0


    for i in range(1,n+1) : 


        sum = sum + (i*i*i*i) 


    return sum

from collections import Counter 


def check_occurences(test_list):


  res = dict(Counter(tuple(ele) for ele in map(sorted, test_list)))


  return  (res)

def check_String(str): 


    flag_l = False


    flag_n = False


    for i in str: 


        if i.isalpha(): 


            flag_l = True  


        if i.isdigit(): 


            flag_n = True


    return flag_l and flag_n

def reverse_string_list(stringlist):


    result = [x[::-1] for x in stringlist]


    return result

import re


pattern = 'fox'


text = 'The quick brown fox jumps over the lazy dog.'


def find_literals(text, pattern):


  match = re.search(pattern, text)


  s = match.start()


  e = match.end()


  return (match.re.pattern, s, e)

def concatenate_nested(test_tup1, test_tup2):


  res = test_tup1 + test_tup2


  return (res)

import re


text = 'Python Exercises'


def replace_spaces(text):


  text =text.replace (" ", "_")


  return (text)


  text =text.replace ("_", " ")


  return (text)

def mul_even_odd(list1):


    first_even = next((el for el in list1 if el%2==0),-1)


    first_odd = next((el for el in list1 if el%2!=0),-1)


    return (first_even*first_odd)

def remove_words(list1, charlist):


    new_list = []


    for line in list1:


        new_words = ' '.join([word for word in line.split() if not any([phrase in word for phrase in charlist])])


        new_list.append(new_words)


    return new_list

import heapq


def small_nnum(list1,n):


  smallest=heapq.nsmallest(n,list1)


  return smallest


if __name__ == "__main__":
    pass
