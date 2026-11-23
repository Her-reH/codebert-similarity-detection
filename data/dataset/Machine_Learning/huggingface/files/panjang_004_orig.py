from sklearn.model_selection import train_test_split
import pandas as pd
import json
from sklearn.ensemble import RandomForestClassifier
import random
from collections import Counter
import os
from sklearn.neighbors import KNeighborsClassifier


def return_sum(dict):


  sum = 0


  for i in dict.values():


    sum = sum + i


  return sum

from collections import Counter


def count_variable(a,b,c,d):


  c = Counter(p=a, q=b, r=c, s=d)


  return list(c.elements())

def test_duplicate(arraynums):


    nums_set = set(arraynums)    


    return len(arraynums) != len(nums_set)

def big_diff(nums):


     diff= max(nums)-min(nums)


     return diff

def max_difference(test_list):


  temp = [abs(b - a) for a, b in test_list]


  res = max(temp)


  return (res)

def get_Pairs_Count(arr,n,sum):


    count = 0  


    for i in range(0,n):


        for j in range(i + 1,n):


            if arr[i] + arr[j] == sum:


                count += 1


    return count

def multiple_to_single(L):


  x = int("".join(map(str, L)))


  return x

def remove_kth_element(list1, L):


    return  list1[:L-1] + list1[L:]

def diameter_circle(r):


  diameter=2*r


  return diameter

def maximum(a,b):   


    if a >= b: 


        return a 


    else: 


        return b

import re 


def remove_char(S):


  result = re.sub('[\W_]+', '', S) 


  return result

def count_unset_bits(n): 


    count = 0


    x = 1


    while(x < n + 1): 


        if ((x & n) == 0): 


            count += 1


        x = x << 1


    return count

import re


def find_character(string):


  uppercase_characters = re.findall(r"[A-Z]", string) 


  lowercase_characters = re.findall(r"[a-z]", string) 


  numerical_characters = re.findall(r"[0-9]", string) 


  special_characters = re.findall(r"[, .!?]", string) 


  return uppercase_characters, lowercase_characters, numerical_characters, special_characters

def month_season(month,days):


 if month in ('January', 'February', 'March'):


	 season = 'winter'


 elif month in ('April', 'May', 'June'):


	 season = 'spring'


 elif month in ('July', 'August', 'September'):


	 season = 'summer'


 else:


	 season = 'autumn'


 if (month == 'March') and (days > 19):


	 season = 'spring'


 elif (month == 'June') and (days > 20):


	 season = 'summer'


 elif (month == 'September') and (days > 21):


	 season = 'autumn'


 elif (month == 'October') and (days > 21):


	 season = 'autumn'


 elif (month == 'November') and (days > 21):


	 season = 'autumn'


 elif (month == 'December') and (days > 20):


	 season = 'winter'


 return season

def harmonic_sum(n):


  if n < 2:


    return 1


  else:


    return 1 / n + (harmonic_sum(n - 1))

import re


def text_match_two_three(text):


        patterns = 'ab{2,3}'


        if re.search(patterns,  text):


                return 'Found a match!'


        else:


                return('Not matched!')

def add_K_element(test_list, K):


  res = [tuple(j + K for j in sub ) for sub in test_list]


  return (res)

def tetrahedral_number(n): 


	return (n * (n + 1) * (n + 2)) / 6


if __name__ == "__main__":
    pass
