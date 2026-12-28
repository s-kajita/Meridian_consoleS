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

plt.figure()
Tcycle = np.array(df['Tcycle'])
esp32_time = np.array(df['esp32_time0'])  
board_frame = np.array(df['board_frame'])

plt.subplot(211)
plt.plot(Tcycle[0:-1],np.diff(board_frame))
plt.xlabel('time [s]')
plt.ylabel('increment')
plt.title(os.path.basename(__file__))

plt.subplot(212)
plt.plot(Tcycle[0:-1],np.diff(esp32_time))
plt.ylim(-2,40)
plt.ylabel('[ms]')
plt.xlabel('time [s]')

plt.show()

