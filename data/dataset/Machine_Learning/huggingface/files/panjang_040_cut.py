import sys
from collections import Counter
from sklearn.pipeline import Pipeline
import pandas as pd
import math
import os
import json
from sklearn.neighbors import KNeighborsClassifier


from itertools import groupby

def extract_elements(numbers, n):
    result = [i for i, j in groupby(numbers) if len(list(j)) == n]
    return result

def big_sum(nums):
    sum = max(nums) + min(nums)
    return sum

def find_tuples(test_list, K):
    res = [sub for sub in test_list if all(ele % K == 0 for ele in sub)]
    return (str(res))

def odd_position(nums):
    return all(nums[i] % 2 == i % 2 for i in range(len(nums)))

def count_ways(n): 
    A = [0] * (n + 1) 
    B = [0] * (n + 1) 
    A[0] = 1
    A[1] = 0
    B[0] = 0
    B[1] = 1
    for i in range(2, n+1): 
        A[i] = A[i - 2] + 2 * B[i - 1] 
        B[i] = A[i - 1] + B[i - 2] 
    return A[n]

def sub_list(nums1, nums2):
    result = map(lambda x, y: x - y, nums1, nums2)
    return list(result)


if __name__ == "__main__":
    pass
