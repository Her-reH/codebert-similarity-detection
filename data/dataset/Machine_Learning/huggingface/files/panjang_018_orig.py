import json
import random
from collections import Counter
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier


def Sum_of_Inverse_Divisors(N,Sum): 


    ans = float(Sum)*1.0 /float(N);  


    return round(ans,2);

def interleave_lists(list1,list2,list3):


    result = [el for pair in zip(list1, list2, list3) for el in pair]


    return result

def first_Element(arr,n,k): 


    count_map = {}; 


    for i in range(0, n): 


        if(arr[i] in count_map.keys()): 


            count_map[arr[i]] += 1


        else: 


            count_map[arr[i]] = 1


        i += 1


    for i in range(0, n):  


        if (count_map[arr[i]] == k): 


            return arr[i] 


        i += 1 


    return -1

def last(arr,x,n):


    low = 0


    high = n - 1


    res = -1  


    while (low <= high):


        mid = (low + high) // 2 


        if arr[mid] > x:


            high = mid - 1


        elif arr[mid] < x:


            low = mid + 1


        else:


            res = mid


            low = mid + 1


    return res

def perimeter(diameter,height) : 


    return 2*(diameter+height)

def min_Swaps(s1,s2) :  


    c0 = 0; c1 = 0;  


    for i in range(len(s1)) :  


        if (s1[i] == '0' and s2[i] == '1') : 


            c0 += 1;    


        elif (s1[i] == '1' and s2[i] == '0') : 


            c1 += 1;  


    result = c0 // 2 + c1 // 2;  


    if (c0 % 2 == 0 and c1 % 2 == 0) : 


        return result;  


    elif ((c0 + c1) % 2 == 0) : 


        return result + 2;  


    else : 


        return -1;

def replace_blank(str1,char):


 str2 = str1.replace(' ', char)


 return str2

import re


def match_num(string):


    text = re.compile(r"^5")


    if text.match(string):


        return True


    else:


        return False

def volume_cylinder(r,h):


  volume=3.1415*r*r*h


  return volume

def median_numbers(a,b,c):


 if a > b:


    if a < c:


        median = a


    elif b > c:


        median = b


    else:


        median = c


 else:


    if a > c:


        median = a


    elif b < c:


        median = b


    else:


        median = c


 return median

def max_of_nth(test_list, N):


  res = max([sub[N] for sub in test_list])


  return (res)

def surfacearea_cylinder(r,h):


  surfacearea=((2*3.1415*r*r) +(2*3.1415*r*h))


  return surfacearea

def count_first_elements(test_tup):


  for count, ele in enumerate(test_tup):


    if isinstance(ele, tuple):


      break


  return (count)


if __name__ == "__main__":
    pass
