import numpy as np
import pandas as pd
import os

os.chdir(r'D:\compiler\pycode\data')
df = pd.read_csv("winemag-data_first150k.csv")

"""
缺失值处理
fillna实现缺失值的填充
dropna实现缺失值的删除
replace实现数据的替换
df.info()
df.describe()
df.dropna()不会修改原数据,默认删行
df.dropna(inplace=True)

pd.isnull(df)判断每列的每个值是否为空
pd.notnull(df)判断每列的每个值是否不为空
np.all(pd.notnull(df))整列都是True，结果才是True

df['列名'].fillna(df['列名'].mean(), inplace=True))参一为填充值
for循环的方式，使用每列的平均值来填充各列的缺失值
for col_name in df.columns:
 if df[col_name].isna().any()
 print(col_name))
 df[col_name].fillna(df[c.ol_name].mean(), inplace=True)]

df.replace('?', np.nan)
df.dropna()
df.replace('?', np.nan).dropna()
"""

"""
数据合并
pd.concat()，默认外连接，不能指定合并字段，默认列合并，参考列名；行合并参考行索引
pd.merge()默认内连接，只能行合并，默认合并同列名字段，
pd.concat([df1, df2])
pd.merge(df1, df2)
"""

"""
分组聚合
df.groupby(['分组字段1', '分组字段1']).agg({
    '列名1':'聚合函数名',
    '列名2':'聚合函数名'})
df.groupby(['分组字段1', '分组字段1']).get_group(('数据名1', '数据名2'))获取某个分组的数据

分组过滤
df.groupby('列名1').filter(lambda x: x['列名2'].mean() > 200)
df.groupby('列名1').列名2.filter(lambda x: x.mean() > 200)#区别是只显示列名2的数据
"""

"""
交叉表和透视表
pd.crosstab(df['列名1'], df['列名2'])#交叉表了解即可

pd.pivot_table(df, values='列名1', index='列名2', columns='列名3', aggfunc='mean')
"""
