import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
import glob
# 引数があればそのファイル、なければ最新のログを使う
file_name = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob("logs/log*.csv"))
print(file_name)

df = pd.read_csv(file_name)

q_label = ['q8','q9','q10']
qd_label = ['qd8','qd9','qd10']

#q_label = ['q1']
#qd_label = ['qd1']

plt.figure()
plt.plot(df['Tcycle'],df[q_label])
plt.plot(df['Tcycle'],df[qd_label],'--')
plt.xlabel('time [s]')
plt.ylabel('[deg]')
plt.legend(q_label+qd_label)
plt.title(f"data:{file_name} /{os.path.basename(__file__)}")
plt.show()

