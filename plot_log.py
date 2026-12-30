from read_log import read_log
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
import glob
# 引数があればそのファイル、なければ最新のログを使う
file_name = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob("logs/log*.csv"))
print(file_name)

df = read_log(file_name)

q_label = ['l_hip_pitch','l_knee_pitch','l_ankle_pitch']
qd_label = [q+'_d' for q in q_label]

#q_label = ['c_head_yaw']

plt.figure()
plt.plot(df['Tcycle'],df[q_label])
plt.plot(df['Tcycle'],df[qd_label],'--')
plt.xlabel('time [s]')
plt.ylabel('[deg]')
plt.legend(q_label+qd_label)
plt.title(f"{file_name} /{os.path.basename(__file__)}")
plt.show()

