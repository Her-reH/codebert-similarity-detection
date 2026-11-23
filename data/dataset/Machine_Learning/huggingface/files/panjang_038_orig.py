import json
import joblib
from pathlib import Path
import sys
import os
from collections import Counter
import math
import numpy as np
from sklearn.model_selection import train_test_split


def chinese_zodiac(year):


 if (year - 2000) % 12 == 0:


     sign = 'Dragon'


 elif (year - 2000) % 12 == 1:


     sign = 'Snake'


 elif (year - 2000) % 12 == 2:


     sign = 'Horse'


 elif (year - 2000) % 12 == 3:


     sign = 'sheep'


 elif (year - 2000) % 12 == 4:


     sign = 'Monkey'


 elif (year - 2000) % 12 == 5:


     sign = 'Rooster'


 elif (year - 2000) % 12 == 6:


     sign = 'Dog'


 elif (year - 2000) % 12 == 7:


     sign = 'Pig'


 elif (year - 2000) % 12 == 8:


     sign = 'Rat'


 elif (year - 2000) % 12 == 9:


     sign = 'Ox'


 elif (year - 2000) % 12 == 10:


     sign = 'Tiger'


 else:


     sign = 'Hare'


 return sign

def div_list(nums1,nums2):


  result = map(lambda x, y: x / y, nums1, nums2)


  return list(result)

class Node: 


	def __init__(self, data): 


		self.data = data 


		self.left = None


		self.right = None


def get_height(root): 


	if root is None: 


		return 0


	return max(get_height(root.left), get_height(root.right)) + 1


def is_tree_balanced(root): 


	if root is None: 


		return True


	lh = get_height(root.left) 


	rh = get_height(root.right) 


	if (abs(lh - rh) <= 1) and is_tree_balanced( 


	root.left) is True and is_tree_balanced( root.right) is True: 


		return True


	return False

def radix_sort(nums):


    RADIX = 10


    placement = 1


    max_digit = max(nums)





    while placement < max_digit:


      buckets = [list() for _ in range( RADIX )]


      for i in nums:


        tmp = int((i / placement) % RADIX)


        buckets[tmp].append(i)


      a = 0


      for b in range( RADIX ):


        buck = buckets[b]


        for i in buck:


          nums[a] = i


          a += 1


      placement *= RADIX


    return nums


if __name__ == "__main__":
    pass
