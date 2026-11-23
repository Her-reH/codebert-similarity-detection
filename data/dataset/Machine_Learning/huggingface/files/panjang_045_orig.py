from sklearn.ensemble import RandomForestClassifier
import os
import matplotlib.pyplot as plt
import sys
import json
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter


import itertools


def remove_duplicate(list1):


 list.sort(list1)


 remove_duplicate = list(list1 for list1,_ in itertools.groupby(list1))


 return remove_duplicate

def insert_element(list,element):


 list = [v for elt in list for v in (element, elt)]


 return list

def list_tuple(listx):


  tuplex = tuple(listx)


  return tuplex

def Check_Solution(a,b,c):  


    if b == 0:  


        return ("Yes")  


    else: 


        return ("No")

import math


def is_not_prime(n):


    result = False


    for i in range(2,int(math.sqrt(n)) + 1):


        if n % i == 0:


            result = True


    return result

def find_Max(arr,low,high): 


    if (high < low): 


        return arr[0] 


    if (high == low): 


        return arr[low] 


    mid = low + (high - low) // 2 


    if (mid < high and arr[mid + 1] < arr[mid]): 


        return arr[mid] 


    if (mid > low and arr[mid] < arr[mid - 1]): 


        return arr[mid - 1]  


    if (arr[low] > arr[mid]): 


        return find_Max(arr,low,mid - 1) 


    else: 


        return find_Max(arr,mid + 1,high)

def average_tuple(nums):


    result = [sum(x) / len(x) for x in zip(*nums)]


    return result

def count_Pairs(arr,n): 


    cnt = 0; 


    for i in range(n): 


        for j in range(i + 1,n): 


            if (arr[i] == arr[j]): 


                cnt += 1; 


    return cnt;

import heapq


def expensive_items(items,n):


  expensive_items = heapq.nlargest(n, items, key=lambda s: s['price'])


  return expensive_items

def sort_numeric_strings(nums_str):


    result = [int(x) for x in nums_str]


    result.sort()


    return result

import re 


def replace(string, char): 


    pattern = char + '{2,}'


    string = re.sub(pattern, char, string) 


    return string

def even_bit_toggle_number(n) : 


    res = 0; count = 0; temp = n    


    while(temp > 0 ) : 


        if (count % 2 == 0) : 


            res = res | (1 << count)      


        count = count + 1


        temp >>= 1 


    return n ^ res

def float_sort(price):


  float_sort=sorted(price, key=lambda x: float(x[1]), reverse=True)


  return float_sort

def find_substring(str1, sub_str):


   if any(sub_str in s for s in str1):


       return True


   return False

def is_sublist(l, s):


	sub_set = False


	if s == []:


		sub_set = True


	elif s == l:


		sub_set = True


	elif len(s) > len(l):


		sub_set = False


	else:


		for i in range(len(l)):


			if l[i] == s[0]:


				n = 1


				while (n < len(s)) and (l[i+n] == s[n]):


					n += 1				


				if n == len(s):


					sub_set = True


	return sub_set

def check_element(list,element):


  check_element=all(v== element for v in list)


  return check_element


if __name__ == "__main__":
    pass
