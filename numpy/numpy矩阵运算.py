import numpy as np

#矩阵运算 + - *
x = np.array([[1, 2, 3], [4, 5, 6]])
y = np.array([[6, 23], [-1, 7], [8, 9]])
#矩阵乘法
print(x.dot(y))
print(np.dot(x, y))
print(x @ y)