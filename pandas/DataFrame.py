import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#通过字典+列表创建DataFrame对象
info1 = {
    'name': ['小明', '小红', '小亮'],
    'gender': ['男', '女', '未知'],
    'age': [32, 18, 44]
}
df1 = pd.DataFrame(info1)
print(df1)

#通过列表+元组（列表）创建DataFrame对象
info2 = [
    ('小明', '男', 32),
    ('小红', '女', 18),
    ('小亮', '未知', 44)
]
df2 = pd.DataFrame(info2, columns=['name', 'gender', 'age'])
print(df2)

#通过numpy的ndarray创建DataFrame对象
arr = np.arange(12).reshape(3, 4)
df3 = pd.DataFrame(arr, columns=[i for i in 'abcd'])
print(df3)




df4 = pd.DataFrame(np.random.randint(40, 101, (10, 5)))
df_columns = ['语文', '数学', '英语', '政治', '体育']
df_index = ['同学' + str(i) for i in range(df4.shape[0])]
df4.columns = df_columns
df4.index = df_index
print(df4)

"""
DateFrame基本属性
df.shape
df.index
df.columns
df.values
df.T

DateFrame基本函数
df.head()#默认5条
df.tail()
df.drop()
df.info()#查看详细信息
df.describe()#查看描述性统计信息
df.reset_index()#重置索引列
df.set_index()#重新设置索引列
"""


"""
pandas索引操作
df['列名']['行索引']
df.loc['行索引', '列名']
df.loc['行索引1':'行索引2', '列名1':'列名2']#空格:空格，表示全选,包含'列名1'到'列名2'所有列
df.loc['行索引1':'行索引2', ['列名1','列名2']]#包含'列名1'和'列名2'列
df.iloc['行号1':'行号2', '列号1':'列号2']
df.iloc['行号1':'行号2', ['列号1','列号2']]
"""

"""
pandas赋值操作
df['列名'] = 1
df.列名 = 1   #同上，但有弊端
"""

"""
pandas排序操作
#按值排序
df.sort_values(by='列名', ascending=True)#根据'列名'做升序
df.sort_values(by=['列名1', '列名2'], ascending=[True, False])#根据'列名1'做升序，'列名1'一样时，根据'列名2'做降序
#按索引排序
df.sort_index(ascending=True)#默认升序
#Series对象的排序
df.'列名'.sort_index(ascending=True)
df.'列名'.sort_values(ascending=True)
"""

"""
算数运算
df['列名'] + 2 / df['列名'].add(2)
df['列名'] - 2 / df['列名'].sub(2)
逻辑运算
df[df['列名'] > 23]
df[(df['列名'] > 23) & (df['列名'] < 24)] / df.query('列名 > 23 & 列名 < 24')
df[(df['列名'] == 23.53) | (df['列名'] == 23.67)] / df.query('列名 == 23.53 & 列名 == 23.67') / df[df['列名'].isin([23.53, 23.67])]
统计函数
df.sum()
df['列名'].sum()
df.mean()
df.median()
df.cumsum()
"""

"""
df.apply(自定义函数, axis=0)
#法1
def func(col):
    return col.max() - col.min()
df[['列名1', '列名2']].apply(func)
#法2
df[['列名1', '列名2']].apply(lambda col: col.max() - col.min())

"""
