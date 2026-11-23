from sklearn.preprocessing import StandardScaler
import math
import sys
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import json
import joblib
import os


def sum_digits(n):


  if n == 0:


    return 0


  else:


    return n % 10 + sum_digits(int(n / 10))

def find_kth(arr1, arr2, m, n, k):


	sorted1 = [0] * (m + n)


	i = 0


	j = 0


	d = 0


	while (i < m and j < n):


		if (arr1[i] < arr2[j]):


			sorted1[d] = arr1[i]


			i += 1


		else:


			sorted1[d] = arr2[j]


			j += 1


		d += 1


	while (i < m):


		sorted1[d] = arr1[i]


		d += 1


		i += 1


	while (j < n):


		sorted1[d] = arr2[j]


		d += 1


		j += 1


	return sorted1[k - 1]

def arc_length(d,a):


    pi=22/7


    if a >= 360:


        return None


    arclength = (pi*d) * (a/360)


    return arclength

def length_Of_Last_Word(a): 


    l = 0


    x = a.strip() 


    for i in range(len(x)): 


        if x[i] == " ": 


            l = 0


        else: 


            l += 1


    return l

def unique_Element(arr,n):


    s = set(arr)


    if (len(s) == 1):


        return ('YES')


    else:


        return ('NO')

def merge(a,b):


    c = []


    while len(a) != 0 and len(b) != 0:


        if a[0] < b[0]:


            c.append(a[0])


            a.remove(a[0])


        else:


            c.append(b[0])


            b.remove(b[0])


    if len(a) == 0:


        c += b


    else:


        c += a


    return c


def merge_sort(x):


    if len(x) == 0 or len(x) == 1:


        return x


    else:


        middle = len(x)//2


        a = merge_sort(x[:middle])


        b = merge_sort(x[middle:])


        return merge(a,b)

def all_Characters_Same(s) :


    n = len(s)


    for i in range(1,n) :


        if s[i] != s[0] :


            return False


    return True

def number_of_substrings(str): 


	str_len = len(str); 


	return int(str_len * (str_len + 1) / 2);

from collections import OrderedDict


def remove_duplicate(string):


  result = ' '.join(OrderedDict((w,w) for w in string.split()).keys())


  return result


if __name__ == "__main__":
    pass
