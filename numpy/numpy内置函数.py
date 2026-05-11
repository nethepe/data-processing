import numpy as np

arr1 = np.random.randn(3, 5)#创建标准正态分布的序列
print(arr1)

arr2 = np.ceil(arr1)#向上取整
print(arr2)
print(np.floor(arr1))#向下取整
print(np.rint(arr1))#四舍五入
print(np.abs(arr1))#取绝对值
print(np.multiply(arr1, arr1))#元素级相乘，矩阵行列数一致，各个位置的数对应相乘。
print(arr1 * arr1)#与上述乘法相等
print(np.divide(arr1, arr1))#除法
print(np.where(arr1 > 0, 1, -1))#三目运算符
