from sklearn.neighbors import KNeighborsClassifier
import sys
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from collections import Counter
from sklearn.model_selection import train_test_split
from pathlib import Path
from sklearn.pipeline import Pipeline


def profit_amount(actual_cost,sale_amount): 


 if(actual_cost > sale_amount):


    amount = actual_cost - sale_amount


    return amount


 else:


    return None

from collections import defaultdict 


def freq_element(test_tup):


  res = defaultdict(int)


  for ele in test_tup:


    res[ele] += 1


  return (str(dict(res)))

def count_samepair(list1,list2,list3):


    result = sum(m == n == o for m, n, o in zip(list1,list2,list3))


    return result

def frequency_Of_Smallest(n,arr): 


    mn = arr[0] 


    freq = 1


    for i in range(1,n): 


        if (arr[i] < mn): 


            mn = arr[i] 


            freq = 1


        elif (arr[i] == mn): 


            freq += 1


    return freq

def Check_Solution(a,b,c) : 


    if ((b*b) - (4*a*c)) > 0 : 


        return ("2 solutions") 


    elif ((b*b) - (4*a*c)) == 0 : 


        return ("1 solution") 


    else : 


        return ("No solutions")

def sum_Odd(n): 


    terms = (n + 1)//2


    sum1 = terms * terms 


    return sum1  


def sum_in_Range(l,r): 


    return sum_Odd(r) - sum_Odd(l - 1)

def min_Swaps(str1,str2) : 


    count = 0


    for i in range(len(str1)) : 


        if str1[i] != str2[i] : 


            count += 1


    if count % 2 == 0 : 


        return (count // 2) 


    else : 


        return ("Not Possible")

def Odd_Length_Sum(arr):


    Sum = 0


    l = len(arr)


    for i in range(l):


        Sum += ((((i + 1) *(l - i) + 1) // 2) * arr[i])


    return Sum

def get_item(tup1,index):


  item = tup1[index]


  return item

def second_smallest(numbers):


  if (len(numbers)<2):


    return


  if ((len(numbers)==2)  and (numbers[0] == numbers[1]) ):


    return


  dup_items = set()


  uniq_items = []


  for x in numbers:


    if x not in dup_items:


      uniq_items.append(x)


      dup_items.add(x)


  uniq_items.sort()    


  return  uniq_items[1]

def extract_rear(test_tuple):


  res = list(sub[len(sub) - 1] for sub in test_tuple)


  return (res)

def divisor(n):


  for i in range(n):


    x = len([i for i in range(1,n+1) if not n % i])


  return x

def reverse_Array_Upto_K(input, k): 


  return (input[k-1::-1] + input[k:])

import math


def volume_cone(r,h):


  volume = (1.0/3) * math.pi * r * r * h


  return volume

def is_abundant(n):


    fctrsum = sum([fctr for fctr in range(1, n) if n % fctr == 0])


    return fctrsum > n

def find_rotation_count(A):


    (left, right) = (0, len(A) - 1)


    while left <= right:


        if A[left] <= A[right]:


            return left


        mid = (left + right) // 2


        next = (mid + 1) % len(A)


        prev = (mid - 1 + len(A)) % len(A)


        if A[mid] <= A[next] and A[mid] <= A[prev]:


            return mid


        elif A[mid] <= A[right]:


            right = mid - 1


        elif A[mid] >= A[left]:


            left = mid + 1


    return -1


if __name__ == "__main__":
    pass
