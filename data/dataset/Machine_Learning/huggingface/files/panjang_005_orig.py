import pandas as pd
from sklearn.pipeline import Pipeline
from collections import Counter
import os
import json
from pathlib import Path
import numpy as np
import sys


import math  


def even_binomial_Coeff_Sum( n): 


    return (1 << (n - 1))

def check_subset_list(list1, list2): 


    l1, l2 = list1[0], list2[0] 


    exist = True


    for i in list2: 


        if i not in list1: 


            exist = False


    return exist

def binary_search(item_list,item):


	first = 0


	last = len(item_list)-1


	found = False


	while( first<=last and not found):


		mid = (first + last)//2


		if item_list[mid] == item :


			found = True


		else:


			if item < item_list[mid]:


				last = mid - 1


			else:


				first = mid + 1	


	return found

import re 


def extract_max(input): 


	numbers = re.findall('\d+',input) 


	numbers = map(int,numbers) 


	return max(numbers)

def find_first_occurrence(A, x):


    (left, right) = (0, len(A) - 1)


    result = -1


    while left <= right:


        mid = (left + right) // 2


        if x == A[mid]:


            result = mid


            right = mid - 1


        elif x < A[mid]:


            right = mid - 1


        else:


            left = mid + 1


    return result

def is_undulating(n): 


	if (len(n) <= 2): 


		return False


	for i in range(2, len(n)): 


		if (n[i - 2] != n[i]): 


			return False


	return True

def listify_list(list1):


  result = list(map(list,list1)) 


  return result

def cube_nums(nums):


 cube_nums = list(map(lambda x: x ** 3, nums))


 return cube_nums

def merge(lst):  


    return [list(ele) for ele in list(zip(*lst))]

def count_charac(str1):


 total = 0


 for i in str1:


    total = total + 1


 return total

def remove_tuples(test_list, K):


  res = [ele for ele in test_list if len(ele) != K]


  return (res)

def sum_even_odd(list1):


    first_even = next((el for el in list1 if el%2==0),-1)


    first_odd = next((el for el in list1 if el%2!=0),-1)


    return (first_even+first_odd)

def solution (a, b, n): 


	i = 0


	while i * a <= n: 


		if (n - (i * a)) % b == 0: 


			return ("x = ",i ,", y = ", 


			int((n - (i * a)) / b)) 


			return 0


		i = i + 1


	return ("No solution")


if __name__ == "__main__":
    pass
