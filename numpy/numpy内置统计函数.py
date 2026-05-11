import numpy as np

arr1 = np.arange(15).reshape(3, 5)
print(arr1)
print(np.mean(arr1))#平均值
print(np.sum(arr1))#求和
print(np.std(arr1))#标准差
print(np.var(arr1))#方差
print(np.argmax(arr1))#最大值索引
print(np.argmin(arr1))#最小值索引
print(np.cumsum(arr1))#前n个数的累加和
print(np.cumprod(arr1))#前n个数的累乘
print(np.sum(arr1, axis = 0))#按列统计和
print(np.sum(arr1, axis = 1))#按行统计和
