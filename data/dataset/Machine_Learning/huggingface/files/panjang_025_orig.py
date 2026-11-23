from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from pathlib import Path
from sklearn.preprocessing import StandardScaler
import random
from sklearn.pipeline import Pipeline
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import math


def check_tuples(test_tuple, K):


  res = all(ele in K for ele in test_tuple)


  return (res)

import cmath


def len_complex(a,b):


  cn=complex(a,b)


  length=abs(cn)


  return length

def find_Sum(arr,n): 


    arr.sort() 


    sum = arr[0] 


    for i in range(0,n-1): 


        if (arr[i] != arr[i+1]): 


            sum = sum + arr[i+1]   


    return sum

def max_Abs_Diff(arr,n): 


    minEle = arr[0] 


    maxEle = arr[0] 


    for i in range(1, n): 


        minEle = min(minEle,arr[i]) 


        maxEle = max(maxEle,arr[i]) 


    return (maxEle - minEle)

def is_decimal(num):


    import re


    dnumre = re.compile(r"""^[0-9]+(\.[0-9]{1,2})?$""")


    result = dnumre.search(num)


    return bool(result)

def unique_Characters(str):


    for i in range(len(str)):


        for j in range(i + 1,len(str)): 


            if (str[i] == str[j]):


                return False;


    return True;

def count_Squares(m,n):


    if(n < m):


        temp = m


        m = n


        n = temp


    return ((m * (m + 1) * (2 * m + 1) / 6 + (n - m) * m * (m + 1) / 2))

from collections import Counter 


def count_Occurrence(tup, lst): 


    count = 0


    for item in tup: 


        if item in lst: 


            count+= 1 


    return count

def reverse_words(s):


        return ' '.join(reversed(s.split()))

def sum_Natural(n): 


    sum = (n * (n + 1)) 


    return int(sum) 


def sum_Even(l,r): 


    return (sum_Natural(int(r / 2)) - sum_Natural(int((l - 1) / 2)))

def count_odd(array_nums):


   count_odd = len(list(filter(lambda x: (x%2 != 0) , array_nums)))


   return count_odd

from collections import deque


def check_expression(exp):


    if len(exp) & 1:


        return False


    stack = deque()


    for ch in exp:


        if ch == '(' or ch == '{' or ch == '[':


            stack.append(ch)


        if ch == ')' or ch == '}' or ch == ']':


            if not stack:


                return False


            top = stack.pop()


            if (top == '(' and ch != ')') or (top == '{' and ch != '}' or (top == '[' and ch != ']')):


                return False


    return not stack


if __name__ == "__main__":
    pass
