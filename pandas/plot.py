import pandas as pd
import matplotlib.pyplot as plt
# import seaborn as sns
import os

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

os.chdir(r'D:\compiler\pycode')

df = pd.read_csv('./data/winemag-data_first150k.csv', index_col=0)
# print(df.info())
# print(df.describe())
# print(df.columns)

#法一
# print(df.groupby('province', as_index=False).points.count().sort_values('points', ascending=False).head(10))
#法二
print(df['province'].value_counts().head(10))#head()默认5个

# df['province'].value_counts().head(10).plot.line()#与下述相等的折线图
# df['province'].value_counts().head(10).plot()#语法糖

# df['province'].value_counts().head(10).plot.bar(figsize=(10, 5), fontsize = 8, color=['r', 'g', 'b', 'y', 'c', 'm', 'k', 'pink', 'gray'])


text_kwargs = dict(figsize=(10, 5), fontsize = 8, color=['r', 'g', 'b', 'y', 'c', 'm', 'k', 'pink', 'gray'])

#1.计算葡萄酒最多的10个产地
# df['province'].value_counts().head(10).plot.bar(**text_kwargs)

#2.计算葡萄酒最多的10个产地的占比
(df['province'].value_counts().head(10) / len(df)).plot.bar(**text_kwargs)

#3.每个评分的葡萄酒种类数
# df['points'].value_counts().sort_index().plot.area(**text_kwargs)

plt.show()

