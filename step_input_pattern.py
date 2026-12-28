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

Ntarget = 1   # c_head_yaw

dof = len(joint_names)

q_joints = [0.0]*dof
q_pattern = []
for t in time:
    # ステップパターン生成
    if t < 2.0:
        step_u = 0.0
    elif t < 4.0:
        step_u = np.deg2rad(30.0)
    elif t < 6.0:
        step_u = np.deg2rad(0.0)
    elif t < 8.0:
        step_u = np.deg2rad(-30.0)
    else:
        step_u = np.deg2rad(0.0) 

    q_joints[Ntarget] = step_u
    q_pattern.append(q_joints.copy())  # コピーしないと全行が最終値になる

np.savetxt('patterns/step_input.csv',q_pattern,fmt='%.12e',delimiter=',')

# グラフ表示
q_deg = np.rad2deg(np.array(q_pattern))

fig, ax = plt.subplots(figsize=(8, 4))

ax.plot(time, q_deg[:, Ntarget], color='#2a78d6', linewidth=2, drawstyle='steps-post')
ax.set_title(f'Step input: {joint_names[Ntarget]}')
ax.set_xlabel('Time [s]')
ax.set_ylabel('Joint angle [deg]')
ax.set_xlim(0, EndTime)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()

input("Press Enter to exit...")
