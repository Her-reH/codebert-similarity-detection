from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import sys
from sklearn.pipeline import Pipeline
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt


from collections import Counter


def add_dict(d1,d2):


   add_dict = Counter(d1) + Counter(d2)


   return add_dict

def add_list(nums1,nums2):


  result = map(lambda x, y: x + y, nums1, nums2)


  return list(result)

def get_Inv_Count(arr,n): 


    inv_count = 0


    for i in range(n): 


        for j in range(i + 1,n): 


            if (arr[i] > arr[j]): 


                inv_count += 1


    return inv_count

def is_valid_parenthese( str1):


        stack, pchar = [], {"(": ")", "{": "}", "[": "]"}


        for parenthese in str1:


            if parenthese in pchar:


                stack.append(parenthese)


            elif len(stack) == 0 or pchar[stack.pop()] != parenthese:


                return False


        return len(stack) == 0

import math


def radian_degree(degree):


 radian = degree*(math.pi/180)


 return radian

from heapq import merge


def combine_lists(num1,num2):


  combine_lists=list(merge(num1, num2))


  return combine_lists

def neg_nos(list1):


  for num in list1: 


    if num < 0: 


       return num

import math


def lateralsurface_cone(r,h):


  l = math.sqrt(r * r + h * h)


  LSA = math.pi * r  * l


  return LSA

def largest_pos(list1): 


    max = list1[0] 


    for x in list1: 


        if x > max : 


             max = x  


    return max

def tuple_to_float(test_tup):


  res = float('.'.join(str(ele) for ele in test_tup))


  return (res)

import sys 


def solve(a,n):   


    mx = -sys.maxsize - 1


    for j in range(1,n):  


        if (mx > a[j]):  


            return False  


        mx = max(mx,a[j - 1])    


    return True

def add_consecutive_nums(nums):


    result = [b+a for a, b in zip(nums[:-1], nums[1:])]


    return result

def find_last_occurrence(A, x):


    (left, right) = (0, len(A) - 1)


    result = -1


    while left <= right:


        mid = (left + right) // 2


        if x == A[mid]:


            result = mid


            left = mid + 1


        elif x < A[mid]:


            right = mid - 1


        else:


            left = mid + 1


    return result

def check_greater(test_tup1, test_tup2):


  res = all(x < y for x, y in zip(test_tup1, test_tup2))


  return (res)

def min_Ops(arr,n,k): 


    max1 = max(arr) 


    res = 0


    for i in range(0,n):  


        if ((max1 - arr[i]) % k != 0): 


            return -1 


        else: 


            res += (max1 - arr[i]) / k 


    return int(res)

def move_first(test_list):


  test_list = test_list[-1:] + test_list[:-1]  


  return test_list

def count_list(input_list): 


    return (len(input_list))**2

def get_carol(n): 


	result = (2**n) - 1


	return result * result - 2

def pos_count(list):


  pos_count= 0


  for num in list: 


    if num >= 0: 


      pos_count += 1


  return pos_count


if __name__ == "__main__":
    pass
