import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False


x = range(60)
y1 = [random.uniform(10, 25) for i in x]
y2 = [random.uniform(1, 3) for i in x]

plt.figure(figsize=(10,5), dpi=80)
plt.plot(x, y1, label='上海')
plt.plot(x, y2, label='北京')

plt.legend(loc='best')

x_ticks_label = [f'11点{i}分' for i in x]
y_ticks = range(40)
plt.xticks(x[::5], x_ticks_label[::5])
plt.yticks(y_ticks[::5])

#样式默认实线-  虚线--  点划线-.  点虚线:  空格''     清晰度alpha默认1
plt.grid(linestyle='--', color='r', alpha=0.1)

plt.xlabel('时间', fontsize=12)
plt.ylabel('温度', fontsize=12)
plt.title('中午11点到12点温度变化图', fontsize=20)

plt.savefig('./fig/test.png')

plt.show()

