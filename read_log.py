import pandas as pd

# 旧ログの列番号順(q1..q22)の関節名。Meridian_consoleS.py の KHR3HV_JOINT_NAMES と同じ順
JOINT_NAMES = [
    'c_head_yaw',  'l_shoulder_pitch', 'l_shoulder_roll', 'l_elbow_yaw', 'l_elbow_pitch',
    'l_hip_yaw', 'l_hip_roll', 'l_hip_pitch', 'l_knee_pitch', 'l_ankle_pitch', 'l_ankle_roll',
    'c_chest_yaw', 'r_shoulder_pitch', 'r_shoulder_roll', 'r_elbow_yaw', 'r_elbow_pitch',
    'r_hip_yaw', 'r_hip_roll', 'r_hip_pitch', 'r_knee_pitch', 'r_ankle_pitch', 'r_ankle_roll',
]


def read_log(file_name):
    """ログを読み込む。旧形式の列名(q1, qd1, ...)は関節名(c_head_yaw, c_head_yaw_d, ...)に変換する"""
    old_to_new = {}
    for i, name in enumerate(JOINT_NAMES, start=1):
        old_to_new[f'q{i}'] = name            # 計測値
        old_to_new[f'qd{i}'] = name + '_d'    # 指令値
    return pd.read_csv(file_name).rename(columns=old_to_new)
