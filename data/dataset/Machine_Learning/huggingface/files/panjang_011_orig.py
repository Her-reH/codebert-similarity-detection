from sklearn.neighbors import KNeighborsClassifier
import json
from collections import Counter
import sys
import joblib
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier


import bisect


def right_insertion(a, x):


    i = bisect.bisect_right(a, x)


    return i

def lcm(x, y):


   if x > y:


       z = x


   else:


       z = y


   while(True):


       if((z % x == 0) and (z % y == 0)):


           lcm = z


           break


       z += 1


   return lcm

def min_length(list1):


   min_length = min(len(x) for x in  list1 )  


   min_list = min((x) for x in   list1)


   return(min_length, min_list)

def extract_column(list1, n):


   result = [i.pop(n) for i in list1]


   return result

def len_log(list1):


    max=len(list1[0])


    for i in list1:


        if len(i)>max:


            max=len(i)


    return max

import math 


def get_sum(n): 


	sum = 0


	i = 1


	while i <= (math.sqrt(n)): 


		if n%i == 0: 


			if n/i == i : 


				sum = sum + i 


			else: 


				sum = sum + i 


				sum = sum + (n / i ) 


		i = i + 1


	sum = sum - n 


	return sum


def check_abundant(n): 


	if (get_sum(n) > n): 


		return True


	else: 


		return False

def index_multiplication(test_tup1, test_tup2):


  res = tuple(tuple(a * b for a, b in zip(tup1, tup2))


   for tup1, tup2 in zip(test_tup1, test_tup2))


  return (res)

def tup_string(tup1):


  str =  ''.join(tup1)


  return str

def last(n):


   return n[-1]


def sort_list_last(tuples):


  return sorted(tuples, key=last)

import cmath  


def convert(numbers):    


  num = cmath.polar(numbers)  


  return (num)

def odd_bit_set_number(n):


    count = 0;res = 0;temp = n


    while temp > 0:


        if count % 2 == 0:


            res |= (1 << count)


        count += 1


        temp >>= 1


    return (n | res)

import re


def text_match(text):


  patterns = '^[a-z]+_[a-z]+$'


  if re.search(patterns,  text):


    return ('Found a match!')


  else:


    return ('Not matched!')

import re


def occurance_substring(text,pattern):


 for match in re.finditer(pattern, text):


    s = match.start()


    e = match.end()


    return (text[s:e], s, e)

import math


def get_First_Set_Bit_Pos(n):


     return math.log2(n&-n)+1

def find_missing(ar,N): 


    l = 0


    r = N - 1


    while (l <= r):  


        mid = (l + r) / 2


        mid= int (mid) 


        if (ar[mid] != mid + 1 and ar[mid - 1] == mid): 


            return (mid + 1)  


        elif (ar[mid] != mid + 1): 


            r = mid - 1 


        else: 


            l = mid + 1


    return (-1)

import collections as ct


def merge_dictionaries_three(dict1,dict2, dict3):


    merged_dict = dict(ct.ChainMap({},dict1,dict2,dict3))


    return merged_dict

def div_of_nums(nums,m,n):


 result = list(filter(lambda x: (x % m == 0 and x % n == 0), nums)) 


 return result


if __name__ == "__main__":
    pass
