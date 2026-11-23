import random
import math
import matplotlib.pyplot as plt
import json
from sklearn.linear_model import LogisticRegression
import os
from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import numpy as np
import sys


def check_min_heap(arr, i):


    if 2 * i + 2 > len(arr):


        return True


    left_child = (arr[i] <= arr[2 * i + 1]) and check_min_heap(arr, 2 * i + 1)


    right_child = (2 * i + 2 == len(arr)) or (arr[i] <= arr[2 * i + 2] 


                                      and check_min_heap(arr, 2 * i + 2))


    return left_child and right_child

def recur_gcd(a, b):


	low = min(a, b)


	high = max(a, b)


	if low == 0:


		return high


	elif low == 1:


		return 1


	else:


		return recur_gcd(low, high%low)

def even_bit_toggle_number(n) : 


    res = 0; count = 0; temp = n 


    while (temp > 0) :     


        if (count % 2 == 1) : 


            res = res | (1 << count)      


        count = count + 1


        temp >>= 1 


    return n ^ res

def Find_Max(lst): 


    maxList = max((x) for x in lst) 


    return maxList

def surfacearea_cube(l):


  surfacearea= 6*l*l


  return surfacearea

def sorted_models(models):


 sorted_models = sorted(models, key = lambda x: x['color'])


 return sorted_models

import re 


regex = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'


def check_email(email): 


	if(re.search(regex,email)): 


		return ("Valid Email") 


	else: 


		return ("Invalid Email")

def inversion_elements(test_tup):


  res = tuple(list(map(lambda x: ~x, list(test_tup))))


  return (res)

def even_position(nums):


	return all(nums[i]%2==i%2 for i in range(len(nums)))

def add_dict_to_tuple(test_tup, test_dict):


  test_tup = list(test_tup)


  test_tup.append(test_dict)


  test_tup = tuple(test_tup)


  return (test_tup)

def intersection_array(array_nums1,array_nums2):


 result = list(filter(lambda x: x in array_nums1, array_nums2)) 


 return result

def set_Bit_Number(n): 


    if (n == 0): 


        return 0; 


    msb = 0; 


    n = int(n / 2); 


    while (n > 0): 


        n = int(n / 2); 


        msb += 1; 


    return (1 << msb)

def array_3d(m,n,o):


 array_3d = [[ ['*' for col in range(m)] for col in range(n)] for row in range(o)]


 return array_3d

def check_Type_Of_Triangle(a,b,c): 


    sqa = pow(a,2) 


    sqb = pow(b,2) 


    sqc = pow(c,2) 


    if (sqa == sqa + sqb or sqb == sqa + sqc or sqc == sqa + sqb): 


        return ("Right-angled Triangle") 


    elif (sqa > sqc + sqb or sqb > sqa + sqc or sqc > sqa + sqb): 


        return ("Obtuse-angled Triangle") 


    else: 


        return ("Acute-angled Triangle")

def capitalize_first_last_letters(str1):


     str1 = result = str1.title()


     result =  ""


     for word in str1.split():


        result += word[:-1] + word[-1].upper() + " "


     return result[:-1]

def find_max(test_list):


  res = max(int(j) for i in test_list for j in i)


  return (res)


if __name__ == "__main__":
    pass
