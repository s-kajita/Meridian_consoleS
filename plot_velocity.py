from read_log import read_log
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
import glob
from scipy.signal import savgol_filter
# 引数があればそのファイル、なければ最新のログを使う
file_name = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob("logs/log*.csv"))
print(file_name)

df = read_log(file_name)

DT = 0.01   # サンプリング周期 [s]
SG_WINDOW = 11   # Savitzky-Golayフィルタの窓長 [サンプル]（奇数、大きいほど滑らか）
SG_ORDER = 2     # 多項式の次数（SG_WINDOW未満）

q_label = ['l_hip_pitch','l_knee_pitch','l_ankle_pitch']

#q_label = ['c_head_yaw']

# 位置の中心差分で速度を計算（両端は片側差分）
position = df[q_label].to_numpy()
velocity = np.gradient(position, DT, axis=0)

# Savitzky-Golayフィルタで平滑化した速度（位置に多項式を当てはめて微分）
velocity_sg = savgol_filter(position, SG_WINDOW, SG_ORDER, deriv=1, delta=DT, axis=0)

plt.figure()
for i, q in enumerate(q_label):
    plt.plot(df['Tcycle'],velocity[:,i],color=f"C{i}",alpha=0.25,linewidth=0.8)   # 平滑化前
    plt.plot(df['Tcycle'],velocity_sg[:,i],color=f"C{i}",label=f"d{q}/dt")
plt.xlabel('time [s]')
plt.ylabel('[deg/s]')
plt.legend()
plt.title(f"data:{file_name} /{os.path.basename(__file__)}")
plt.show()
