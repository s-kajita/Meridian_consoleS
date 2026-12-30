import numpy as np
import matplotlib.pyplot as plt

# 時刻配列
Dtime = 0.01  # [s]  = 100Hz
EndTime = 10.0  # [s]
N = int(EndTime / Dtime)

time = np.array(range(N+1),float)*Dtime

joint_names = [
    "c_chest_yaw",
    "c_head_yaw",

    "l_shoulder_pitch",
    "l_shoulder_roll",
    "l_elbow_yaw",
    "l_elbow_pitch",

    "r_shoulder_pitch",
    "r_shoulder_roll",
    "r_elbow_yaw",
    "r_elbow_pitch",
   
    "l_hip_yaw",
    "l_hip_roll",
    "l_hip_pitch",
    "l_knee_pitch",
    "l_ankle_pitch",
    "l_ankle_roll",

    "r_hip_yaw",
    "r_hip_roll",
    "r_hip_pitch",
    "r_knee_pitch",
    "r_ankle_pitch",
    "r_ankle_roll",
]

# (hip_pitch, knee_pitch, ankle_pitch) [deg]  左右の脚に同じ値を与える
HOME       = (-10.0, 20.0, -10.0)
SQUAT_DOWN = (-20.0, 40.0, -20.0)
SQUAT_UP   = ( 0.0, 0.0,  0.0)

target_names = ["hip_pitch", "knee_pitch", "ankle_pitch"]
l_index = [joint_names.index("l_"+name) for name in target_names]
r_index = [joint_names.index("r_"+name) for name in target_names]

# コンソールは送信時に角度を0.01度単位でint()により切り捨てるため、deg→rad→degの丸め誤差で
# 0.01度小さくならないように、絶対値をごくわずかに大きくしておく
EPS_DEG = 1e-6

dof = len(joint_names)

q_joints = [0.0]*dof
q_pattern = []
for t in time:
    # ステップパターン生成
    if t < 2.0:
        pose = HOME
    elif t < 4.0:
        pose = SQUAT_DOWN
    elif t < 6.0:
        pose = HOME
    elif t < 8.0:
        pose = SQUAT_UP
    else:
        pose = HOME

    for l, r, deg in zip(l_index, r_index, pose):
        q_joints[l] = q_joints[r] = np.deg2rad(deg + np.sign(deg)*EPS_DEG)
    q_pattern.append(q_joints.copy())  # コピーしないと全行が最終値になる

np.savetxt('patterns/step_input_squat.csv',q_pattern,fmt='%.12e',delimiter=',')

# グラフ表示（左右同じなので左脚のみ）
q_deg = np.rad2deg(np.array(q_pattern))

fig, ax = plt.subplots(figsize=(8, 4))

# 股と足首は同じ値で重なるため、足首は破線で表示
for i, name, color, style in zip(l_index, target_names, ['#2a78d6', '#f47230', '#00b894'], ['-', '-', '--']):
    ax.plot(time, q_deg[:, i], color=color, linewidth=2, linestyle=style, drawstyle='steps-post', label=name)
ax.set_title('Step input: squat (both legs)')
ax.set_xlabel('Time [s]')
ax.set_ylabel('Joint angle [deg]')
ax.set_xlim(0, EndTime)
ax.grid(alpha=0.3)
ax.legend(loc='upper right')

plt.tight_layout()
plt.show()

input("Press Enter to exit...")
