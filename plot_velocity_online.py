from read_log import read_log
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
import glob
from scipy.signal import savgol_filter, savgol_coeffs

DT = 0.01        # サンプリング周期 [s]
#SG_WINDOW = 11   # 窓長 [サンプル]（大きいほど滑らかだが遅れが増える）
SG_WINDOW = 11
SG_ORDER = 2     # 多項式の次数（1:ノイズに強いが (SG_WINDOW-1)/2 サンプル遅れる, 2:遅れは小さいがノイズが増える）

LPF_TAU = 0.03   # 1次遅れフィルタの時定数 [s]（大きいほど滑らかだが遅れが増える）


class FirstOrderVelocity:
    """後退差分 + 1次遅れフィルタによる実時間用の速度推定

    制御ループで1周期に1回 update() を呼ぶ:
        vel_est = FirstOrderVelocity()
        velocity = vel_est.update(position)   # position: スカラーまたは関節角の配列
    """
    def __init__(self, dt=DT, tau=LPF_TAU):
        self.dt = dt
        self.alpha = dt/(tau + dt)   # 1次遅れ 1/(tau*s+1) の後退オイラー離散化
        self.reset()

    def reset(self):
        self.prev = None
        self.velocity = None

    def update(self, position):
        position = np.array(position, dtype=float)   # 呼び出し側で上書きされてもよいようにコピー
        if self.prev is None:
            self.velocity = np.zeros_like(position)   # 初回は速度0から開始
        else:
            diff = (position - self.prev)/self.dt
            self.velocity = self.velocity + self.alpha*(diff - self.velocity)
        self.prev = position
        return self.velocity


class OnlineVelocity:
    """過去と現在の位置だけを使う実時間用の速度推定（片側Savitzky-Golayフィルタ）

    制御ループで1周期に1回 update() を呼ぶ:
        vel_est = OnlineVelocity()
        velocity = vel_est.update(position)   # position: スカラーまたは関節角の配列
    """
    def __init__(self, dt=DT, window=SG_WINDOW, order=SG_ORDER):
        # 窓の最新点（pos=window-1）での微分係数。古い順のデータとの内積で速度になる
        self.coeffs = savgol_coeffs(window, order, deriv=1, delta=dt, pos=window-1, use='dot')
        self.window = window
        self.buf = None

    def reset(self):
        self.buf = None

    def update(self, position):
        position = np.asarray(position, dtype=float)
        if self.buf is None:
            # 初回は現在位置で窓を埋める（速度0から開始）
            self.buf = np.repeat(position[np.newaxis], self.window, axis=0)
        else:
            self.buf[:-1] = self.buf[1:].copy()
            self.buf[-1] = position
        return self.coeffs @ self.buf


if __name__ == "__main__":
    # 引数があればそのファイル、なければ最新のログを使う
    file_name = sys.argv[1] if len(sys.argv) > 1 else max(glob.glob("logs/log*.csv"))
    print(file_name)

    df = read_log(file_name)

    q_label = ['l_hip_pitch','l_knee_pitch','l_ankle_pitch']

    #q_label = ['c_head_yaw']

    position = df[q_label].to_numpy()

    # 実時間制御と同じように1サンプルずつ計算
    vel_est = FirstOrderVelocity()
    velocity_online = np.array([vel_est.update(p) for p in position])
    # 比較用　単純差分
    velocity = np.gradient(position, DT, axis=0)
    # 比較用: 未来のデータも使うオフライン計算（plot_velocity.pyと同じ、遅れなし）
    velocity_offline = savgol_filter(position, 11, 2, deriv=1, delta=DT, axis=0)

    # 関節ごとに別ウィンドウで表示
    for i, q in enumerate(q_label):
        fig, (ax_pos, ax_vel) = plt.subplots(2, 1, sharex=True, num=f"d{q}/dt")
        # 上段: 位置
        ax_pos.plot(df['Tcycle'],position[:,i],color=f"C{i}",label=q)
        ax_pos.set_ylabel(f"{q} [deg]")
        ax_pos.legend(loc='upper right')
        ax_pos.set_title(f"{file_name} /{os.path.basename(__file__)}")
        # 下段: 速度
        ax_vel.plot(df['Tcycle'],velocity[:,i],color=f"C{i}",alpha=0.25,linewidth=0.8,label='difference')
        ax_vel.plot(df['Tcycle'],velocity_offline[:,i],color='0.6',label='offline')
        ax_vel.plot(df['Tcycle'],velocity_online[:,i],color=f"C{i}",label='online')
        ax_vel.set_xlabel('time [s]')
        ax_vel.set_ylabel(f"d{q}/dt [deg/s]")
        ax_vel.legend(loc='upper right')
    plt.show()
