from sklearn.model_selection import train_test_split
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import math
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
import pandas as pd


def count_Digit(n):


    count = 0


    while n != 0:


        n //= 10


        count += 1


    return count

def remove_list_range(list1, leftrange, rigthrange):


   result = [i for i in list1 if (min(i)>=leftrange and max(i)<=rigthrange)]


   return result

def find_fixed_point(arr, n): 


	for i in range(n): 


		if arr[i] is i: 


			return i 


	return -1

def series_sum(number):


 total = 0


 total = (number * (number + 1) * (2 * number + 1)) / 6


 return total

def even_num(x):


  if x%2==0:


     return True


  else:


    return False

def concatenate_strings(test_tup1, test_tup2):


  res = tuple(ele1 + ele2 for ele1, ele2 in zip(test_tup1, test_tup2))


  return (res)

def Find_Max_Length(lst):  


    maxLength = max(len(x) for x in lst )


    return maxLength

def check_Odd_Parity(x): 


    parity = 0


    while (x != 0): 


        x = x & (x - 1) 


        parity += 1


    if (parity % 2 == 1): 


        return True


    else: 


        return False

def dict_depth(d):


    if isinstance(d, dict):


        return 1 + (max(map(dict_depth, d.values())) if d else 0)


    return 0

def char_frequency(str1):


    dict = {}


    for n in str1:


        keys = dict.keys()


        if n in keys:


            dict[n] += 1


        else:


            dict[n] = 1


    return dict

def check_none(test_tup):


  res = any(map(lambda ele: ele is None, test_tup))


  return (res)

def is_Two_Alter(s):  


    for i in range (len( s) - 2) : 


        if (s[i] != s[i + 2]) : 


            return False


    if (s[0] == s[1]): 


        return False


    return True

class Node: 


	def __init__(self, data): 


		self.data = data 


		self.left = None


		self.right = None


def max_height(node): 


	if node is None: 


		return 0 ; 


	else : 


		left_height = max_height(node.left) 


		right_height = max_height(node.right) 


		if (left_height > right_height): 


			return left_height+1


		else: 


			return right_height+1


if __name__ == "__main__":
    pass
