import numpy as np

#排序
arr = np.array([1, 2, 34, 5])
#法1
arr1 = np.sort(arr)
#法2
arr.sort()
print(arr1)
print(arr)


#去重
arr2 = np.array([[1, 2, 1], [2, 3, 5]])
print(arr2)
print(np.unique(arr2))