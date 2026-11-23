import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier


import re


def remove_lowercase(str1):


  remove_lower = lambda text: re.sub('[a-z]', '', text)


  result =  remove_lower(str1)


  return (result)

def lateralsurface_cube(l):


  LSA = 4 * (l * l)


  return LSA

def max_product_tuple(list1):


    result_max = max([abs(x * y) for x, y in list1] )


    return result_max

def max_sub_array_sum_repeated(a, n, k): 


	max_so_far = -2147483648


	max_ending_here = 0


	for i in range(n*k): 


		max_ending_here = max_ending_here + a[i%n] 


		if (max_so_far < max_ending_here): 


			max_so_far = max_ending_here 


		if (max_ending_here < 0): 


			max_ending_here = 0


	return max_so_far

def get_Number(n, k): 


    arr = [0] * n; 


    i = 0; 


    odd = 1; 


    while (odd <= n):   


        arr[i] = odd; 


        i += 1; 


        odd += 2;


    even = 2; 


    while (even <= n): 


        arr[i] = even; 


        i += 1;


        even += 2; 


    return arr[k - 1];

import re


def pass_validity(p):


 x = True


 while x:  


    if (len(p)<6 or len(p)>12):


        break


    elif not re.search("[a-z]",p):


        break


    elif not re.search("[0-9]",p):


        break


    elif not re.search("[A-Z]",p):


        break


    elif not re.search("[$#@]",p):


        break


    elif re.search("\s",p):


        break


    else:


        return True


        x=False


        break





 if x:


    return False

import heapq as hq


def raw_heap(rawheap):


  hq.heapify(rawheap)


  return rawheap

from collections import Counter 


def max_char(str1):


    temp = Counter(str1) 


    max_char = max(temp, key = temp.get)


    return max_char

def comb_sort(nums):


    shrink_fact = 1.3


    gaps = len(nums)


    swapped = True


    i = 0


    while gaps > 1 or swapped:


        gaps = int(float(gaps) / shrink_fact)


        swapped = False


        i = 0


        while gaps + i < len(nums):


            if nums[i] > nums[i+gaps]:


                nums[i], nums[i+gaps] = nums[i+gaps], nums[i]


                swapped = True


            i += 1


    return nums

import datetime


def check_date(m, d, y):


    try:


        m, d, y = map(int, (m, d, y))


        datetime.date(y, m, d)


        return True


    except ValueError:


        return False

def longest_increasing_subsequence(arr): 


	n = len(arr) 


	longest_increasing_subsequence = [1]*n 


	for i in range (1 , n): 


		for j in range(0 , i): 


			if arr[i] > arr[j] and longest_increasing_subsequence[i]< longest_increasing_subsequence[j] + 1 : 


				longest_increasing_subsequence[i] = longest_increasing_subsequence[j]+1


	maximum = 0


	for i in range(n): 


		maximum = max(maximum , longest_increasing_subsequence[i]) 


	return maximum

def count_digits(num1,num2):


    number=num1+num2


    count = 0


    while(number > 0):


        number = number // 10


        count = count + 1


    return count

import re


def remove_whitespaces(text1):


  return (re.sub(r'\s+', '',text1))


if __name__ == "__main__":
    pass
