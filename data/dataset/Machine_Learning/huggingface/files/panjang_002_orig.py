import sys
import numpy as np
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from collections import Counter
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


import re


def remove_multiple_spaces(text1):


  return (re.sub(' +',' ',text1))

from operator import itemgetter


def index_on_inner_list(list_data, index_no):


    result = sorted(list_data, key=itemgetter(index_no))


    return result

def find_Max_Len_Even(str): 


    n = len(str) 


    i = 0


    currlen = 0


    maxlen = 0


    st = -1


    while (i < n): 


        if (str[i] == ' '): 


            if (currlen % 2 == 0): 


                if (maxlen < currlen): 


                    maxlen = currlen 


                    st = i - currlen 


            currlen = 0 


        else : 


            currlen += 1


        i += 1


    if (currlen % 2 == 0): 


        if (maxlen < currlen): 


            maxlen = currlen 


            st = i - currlen 


    if (st == -1): 


        return "-1" 


    return str[st: st + maxlen]

def perimeter_triangle(a,b,c):


  perimeter=a+b+c


  return perimeter

import re


def road_rd(street):


  return (re.sub('Road$', 'Rd.', street))

from array import array


def negative_count(nums):


    n = len(nums)


    n1 = 0


    for x in nums:


        if x < 0:


            n1 += 1


        else:


          None


    return round(n1/n,2)

def max_sum_of_three_consecutive(arr, n): 


	sum = [0 for k in range(n)] 


	if n >= 1: 


		sum[0] = arr[0] 


	if n >= 2: 


		sum[1] = arr[0] + arr[1] 


	if n > 2: 


		sum[2] = max(sum[1], max(arr[1] + arr[2], arr[0] + arr[2])) 


	for i in range(3, n): 


		sum[i] = max(max(sum[i-1], sum[i-2] + arr[i]), arr[i] + arr[i-1] + sum[i-3]) 


	return sum[n-1]

def surfacearea_cuboid(l,w,h):


  SA = 2*(l*w + l * h + w * h)


  return SA

def cube_Sum(n): 


    sum = 0


    for i in range(1,n + 1): 


        sum += (2*i)*(2*i)*(2*i) 


    return sum

from collections import defaultdict


def grouping_dictionary(l):


    d = defaultdict(list)


    for k, v in l:


        d[k].append(v)


    return d


if __name__ == "__main__":
    pass
