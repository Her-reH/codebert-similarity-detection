import os
from collections import Counter
from sklearn.pipeline import Pipeline
import json
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
import sys
import math


from itertools import groupby 


def extract_elements(numbers, n):


    result = [i for i, j in groupby(numbers) if len(list(j)) == n] 


    return result

def big_sum(nums):


      sum= max(nums)+min(nums)


      return sum

def find_tuples(test_list, K):


  res = [sub for sub in test_list if all(ele % K == 0 for ele in sub)]


  return (str(res))

def odd_position(nums):


	return all(nums[i]%2==i%2 for i in range(len(nums)))

def count_ways(n): 


	A = [0] * (n + 1) 


	B = [0] * (n + 1) 


	A[0] = 1


	A[1] = 0


	B[0] = 0


	B[1] = 1


	for i in range(2, n+1): 


		A[i] = A[i - 2] + 2 * B[i - 1] 


		B[i] = A[i - 1] + B[i - 2] 


	return A[n]

def sub_list(nums1,nums2):


  result = map(lambda x, y: x - y, nums1, nums2)


  return list(result)

def check(string): 


  if len(set(string).intersection("AEIOUaeiou"))>=5: 


    return ('accepted') 


  else: 


    return ("not accepted")

def rotate_right(list1,m,n):


  result =  list1[-(m):]+list1[:-(n)]


  return result

def count_Char(str,x): 


    count = 0


    for i in range(len(str)):  


        if (str[i] == x) : 


            count += 1


    n = 10


    repititions = n // len(str)  


    count = count * repititions  


    l = n % len(str)  


    for i in range(l): 


        if (str[i] == x):  


            count += 1


    return count

def even_ele(test_tuple, even_fnc): 


	res = tuple() 


	for ele in test_tuple: 


		if isinstance(ele, tuple): 


			res += (even_ele(ele, even_fnc), ) 


		elif even_fnc(ele): 


			res += (ele, ) 


	return res 


def extract_even(test_tuple):


  res = even_ele(test_tuple, lambda x: x % 2 == 0)


  return (res)

import re


def start_withp(words):


 for w in words:


        m = re.match("(P\w+)\W(P\w+)", w)


        if m:


            return m.groups()


if __name__ == "__main__":
    pass
