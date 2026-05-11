import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
# from sqlalchemy import create_engine

os.chdir(r'D:\compiler\pycode\demo')#修改相对路径
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

"""
CSV(/tsv)
df = pd.read_csv('路径', sep=',', usecols=['列名'])
df[:10].read_csv('路径', sep=',', index=False)
df[:10].read_csv('路径', sep='\t', index=True)#要索引
df = pd.read_csv('路径', sep='\t', index_col=0)#指定第0列为索引
"""


"""
MySQL


"""

"""
JSON

"""