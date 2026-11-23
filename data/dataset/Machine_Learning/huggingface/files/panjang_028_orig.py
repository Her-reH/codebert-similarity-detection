import joblib
import math
import os
import random
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from collections import Counter
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import json


import re


def check_literals(text, patterns):


  for pattern in patterns:


    if re.search(pattern,  text):


        return ('Matched!')


    else:


        return ('Not Matched!')

def smallest_missing(A, left_element, right_element):


    if left_element > right_element:


        return left_element


    mid = left_element + (right_element - left_element) // 2


    if A[mid] == mid:


        return smallest_missing(A, mid + 1, right_element)


    else:


        return smallest_missing(A, left_element, mid - 1)

def diff_even_odd(list1):


    first_even = next((el for el in list1 if el%2==0),-1)


    first_odd = next((el for el in list1 if el%2!=0),-1)


    return (first_even-first_odd)

def substract_elements(test_tup1, test_tup2):


  res = tuple(map(lambda i, j: i - j, test_tup1, test_tup2))


  return (res)

import re


def camel_to_snake(text):


  str1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)


  return re.sub('([a-z0-9])([A-Z])', r'\1_\2', str1).lower()

def find_Element(arr,ranges,rotations,index) :  


    for i in range(rotations - 1,-1,-1 ) : 


        left = ranges[i][0] 


        right = ranges[i][1] 


        if (left <= index and right >= index) : 


            if (index == left) : 


                index = right 


            else : 


                index = index - 1 


    return arr[index]

def re_order(A):


    k = 0


    for i in A:


        if i:


            A[k] = i


            k = k + 1


    for i in range(k, len(A)):


        A[i] = 0


    return A

def equilibrium_index(arr):


  total_sum = sum(arr)


  left_sum=0


  for i, num in enumerate(arr):


    total_sum -= num


    if left_sum == total_sum:


      return i


    left_sum += num


  return -1

import cmath


def polar_rect(x,y):


 cn = complex(x,y)


 cn=cmath.polar(cn)


 cn1 = cmath.rect(2, cmath.pi)


 return (cn,cn1)

def front_and_rear(test_tup):


  res = (test_tup[0], test_tup[-1])


  return (res)

def specified_element(nums, N):


    result = [i[N] for i in nums]


    return result

def find_Product(arr,n): 


    arr.sort() 


    prod = 1


    for i in range(0,n,1): 


        if (arr[i - 1] != arr[i]): 


            prod = prod * arr[i] 


    return prod;

def remove_empty(list1):


  remove_empty = [x for x in list1 if x]


  return remove_empty

import re


def replace_max_specialchar(text,n):


 return (re.sub("[ ,.]", ":", text, n))

def remove_tuple(test_list):


  res = [sub for sub in test_list if not all(ele == None for ele in sub)]


  return (str(res))

def count_range_in_list(li, min, max):


	ctr = 0


	for x in li:


		if min <= x <= max:


			ctr += 1


	return ctr

def sort_on_occurence(lst): 


	dct = {} 


	for i, j in lst: 


		dct.setdefault(i, []).append(j) 


	return ([(i, *dict.fromkeys(j), len(j)) 


				for i, j in dct.items()])


if __name__ == "__main__":
    pass
