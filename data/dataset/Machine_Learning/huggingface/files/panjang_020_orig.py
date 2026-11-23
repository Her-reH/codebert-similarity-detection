import json
from pathlib import Path
import sys
from sklearn.ensemble import RandomForestClassifier
import math
import random
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from sklearn.model_selection import train_test_split
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def tuple_to_int(nums):


    result = int(''.join(map(str,nums)))


    return result

def is_triangleexists(a,b,c): 


    if(a != 0 and b != 0 and c != 0 and (a + b + c)== 180): 


        if((a + b)>= c or (b + c)>= a or (a + c)>= b): 


            return True 


        else:


            return False


    else:


        return False

import re


def text_uppercase_lowercase(text):


        patterns = '[A-Z]+[a-z]+$'


        if re.search(patterns, text):


                return 'Found a match!'


        else:


                return ('Not matched!')

def sum_column(list1, C):


    result = sum(row[C] for row in list1)


    return result

def first_Missing_Positive(arr,n): 


    ptr = 0


    for i in range(n):


        if arr[i] == 1:


            ptr = 1


            break


    if ptr == 0:


        return(1)


    for i in range(n):


        if arr[i] <= 0 or arr[i] > n:


            arr[i] = 1


    for i in range(n):


        arr[(arr[i] - 1) % n] += n


    for i in range(n):


        if arr[i] <= n:


            return(i + 1)


    return(n + 1)

def multiply_num(numbers):  


    total = 1


    for x in numbers:


        total *= x  


    return total/len(numbers)

def count_even(array_nums):


   count_even = len(list(filter(lambda x: (x%2 == 0) , array_nums)))


   return count_even

def check_monthnumber_number(monthnum3):


  if(monthnum3==4 or monthnum3==6 or monthnum3==9 or monthnum3==11):


    return True


  else:


    return False

def find_Min(arr,low,high): 


    while (low < high): 


        mid = low + (high - low) // 2;   


        if (arr[mid] == arr[high]): 


            high -= 1; 


        elif (arr[mid] > arr[high]): 


            low = mid + 1; 


        else: 


            high = mid; 


    return arr[high];

def tuple_int_str(tuple_str):


    result = tuple((int(x[0]), int(x[1])) for x in tuple_str)


    return result


if __name__ == "__main__":
    pass
