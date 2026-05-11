import numpy as np
import pandas as pd

arr = [10, 20, 30, 40, 50]
arr1 = np.array(arr)
print(arr1)
print(type(arr1))

arr2 = np.arange(0, 10, 2, dtype=np.int32)
print(arr2)
print(type(arr2))
print(arr2.dtype)

arr3 = np.random.rand(3, 5)#默认0.0<=x<0.1
print(arr3)

arr4 = np.random.randint(0, 10, size=(3, 5))#随机整数矩阵
print(arr4)

arr5 = np.random.uniform(0, 10, size=(3, 5))#随机小数矩阵
print(arr5)

arr6 = arr2.astype(np.float32)#转换数据类型
print(arr6)
print(arr6.dtype)

#创建等比数列，参1：起始值，10的指数，参2：结束值，10的指数，参3：元素个数
arr7 = np.logspace(0, 3, 4)
print(arr7)
print(arr7.dtype)
#创建等比数列，参1：起始值，2的指数，参2：结束值，2的指数，参3：元素个数,参4：修改底数，参5：修改数据类型
arr8 = np.logspace(0, 3, 4, base=2, dtype=np.int64)
print(arr8)
print(arr8.dtype)

#创建等差数列，参1：起始值，参2：结束值，参3：元素个数,参4：是否包含结束值，参5：修改数据类型
arr9 = np.linspace(1, 10, 4, endpoint=False, dtype=np.int64)
print(arr9)
print(arr9.dtype)






