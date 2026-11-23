import joblib
import math
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import random
from pathlib import Path
import numpy as np
from collections import Counter
from sklearn.preprocessing import StandardScaler


def find_equal_tuple(Input, k):


  flag = 1


  for tuple in Input:


    if len(tuple) != k:


      flag = 0


      break


  return flag


def get_equal(Input, k):


  if find_equal_tuple(Input, k) == 1:


    return ("All tuples have same length")


  else:


    return ("All tuples do not have same length")

def cummulative_sum(test_list):


  res = sum(map(sum, test_list))


  return (res)

def extract_unique(test_dict):


  res = list(sorted({ele for val in test_dict.values() for ele in val}))


  return res

def count_reverse_pairs(test_list):


  res = sum([1 for idx in range(0, len(test_list)) for idxn in range(idx, len( 


	test_list)) if test_list[idxn] == str(''.join(list(reversed(test_list[idx]))))]) 


  return str(res)

def sort_mixed_list(mixed_list):


    int_part = sorted([i for i in mixed_list if type(i) is int])


    str_part = sorted([i for i in mixed_list if type(i) is str])


    return int_part + str_part

import math


def round_up(a, digits):


    n = 10**-digits


    return round(math.ceil(a / n) * n, digits)

def check(arr,n): 


    g = 0 


    for i in range(1,n): 


        if (arr[i] - arr[i - 1] > 0 and g == 1): 


            return False


        if (arr[i] - arr[i] < 0): 


            g = 1


    return True

def swap_List(newList): 


    size = len(newList) 


    temp = newList[0] 


    newList[0] = newList[size - 1] 


    newList[size - 1] = temp   


    return newList

def overlapping(list1,list2):  


    c=0


    d=0


    for i in list1: 


        c+=1


    for i in list2: 


        d+=1


    for i in range(0,c): 


        for j in range(0,d): 


            if(list1[i]==list2[j]): 


                return 1


    return 0

def parabola_focus(a, b, c): 


  focus= (((-b / (2 * a)),(((4 * a * c) - (b * b) + 1) / (4 * a))))


  return focus

import re 


def check_substring(string, sample) : 


  if (sample in string): 


      y = "\A" + sample 


      x = re.search(y, string) 


      if x : 


          return ("string starts with the given substring") 


      else : 


          return ("string doesnt start with the given substring") 


  else : 


      return ("entered string isnt a substring")

from array import array


def positive_count(nums):


    n = len(nums)


    n1 = 0


    for x in nums:


        if x > 0:


            n1 += 1


        else:


          None


    return round(n1/n,2)

def count_integer(list1):


    ctr = 0


    for i in list1:


        if isinstance(i, int):


            ctr = ctr + 1


    return ctr

import math


def area_tetrahedron(side):


  area = math.sqrt(3)*(side*side)


  return area

def max_occurrences(nums):


    max_val = 0


    result = nums[0] 


    for i in nums:


        occu = nums.count(i)


        if occu > max_val:


            max_val = occu


            result = i 


    return result


if __name__ == "__main__":
    pass
