from collections import Counter
import matplotlib.pyplot as plt
import pandas as pd
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import numpy as np
from sklearn.model_selection import train_test_split


def swap_List(newList): 


    size = len(newList) 


    temp = newList[0] 


    newList[0] = newList[size - 1] 


    newList[size - 1] = temp  


    return newList

import math 


def find_Index(n): 


    x = math.sqrt(2 * math.pow(10,(n - 1))); 


    return round(x);

def greater_specificnum(list,num):


 greater_specificnum=all(x >= num for x in list)


 return greater_specificnum

def cube_Sum(n): 


    sum = 0   


    for i in range(0,n) : 


        sum += (2*i+1)*(2*i+1)*(2*i+1) 


    return sum

def multiply_list(items):


    tot = 1


    for x in items:


        tot *= x


    return tot

def multiples_of_num(m,n): 


    multiples_of_num= list(range(n,(m+1)*n, n)) 


    return list(multiples_of_num)

from copy import deepcopy


def colon_tuplex(tuplex,m,n):


  tuplex_colon = deepcopy(tuplex)


  tuplex_colon[m].append(n)


  return tuplex_colon

def make_flip(ch): 


	return '1' if (ch == '0') else '0'


def get_flip_with_starting_charcter(str, expected): 


	flip_count = 0


	for i in range(len( str)): 


		if (str[i] != expected): 


			flip_count += 1


		expected = make_flip(expected) 


	return flip_count 


def min_flip_to_make_string_alternate(str): 


	return min(get_flip_with_starting_charcter(str, '0'),get_flip_with_starting_charcter(str, '1'))

def find_lists(Input): 


	if isinstance(Input, list): 


		return 1


	else: 


		return len(Input)

def find_first_duplicate(nums):


    num_set = set()


    no_duplicate = -1





    for i in range(len(nums)):





        if nums[i] in num_set:


            return nums[i]


        else:


            num_set.add(nums[i])





    return no_duplicate

def remove_datatype(test_tuple, data_type):


  res = []


  for ele in test_tuple:


    if not isinstance(ele, data_type):


      res.append(ele)


  return (res)

def mul_list(nums1,nums2):


  result = map(lambda x, y: x * y, nums1, nums2)


  return list(result)

def rombus_perimeter(a):


  perimeter=4*a


  return perimeter

def increment_numerics(test_list, K):


  res = [str(int(ele) + K) if ele.isdigit() else ele for ele in test_list]


  return res

def swap_numbers(a,b):


 temp = a


 a = b


 b = temp


 return (a,b)

def last_Two_Digits(N): 


    if (N >= 10): 


        return


    fac = 1


    for i in range(1,N + 1): 


        fac = (fac * i) % 100


    return (fac)

import heapq as hq


def heap_sort(iterable):


    h = []


    for value in iterable:


        hq.heappush(h, value)


    return [hq.heappop(h) for i in range(len(h))]


if __name__ == "__main__":
    pass
