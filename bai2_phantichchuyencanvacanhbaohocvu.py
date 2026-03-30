#Bài 2 – Phân tích chuyên cần và cảnh báo học vụ
import numpy as np

# Ma trận chuyên cần (12 sinh viên, 8 buổi)
attendance = np.array([
    [1,1,1,1,1,1,1,1],
    [1,1,0,1,1,0,1,1],
    [1,0,0,1,1,1,0,1],
    [1,1,1,1,0,1,1,1],
    [0,1,1,0,1,1,1,0],
    [1,1,1,1,1,1,0,1],
    [1,0,1,0,1,0,1,0],
    [1,1,1,1,1,1,1,0],
    [0,0,1,1,0,1,1,1],
    [1,1,1,0,1,1,1,1],
    [1,1,0,0,1,0,1,1],
    [1,1,1,1,1,0,1,1]
])

# 1. Tổng số buổi đi học
present_count = attendance.sum(axis=1)

# 2. Tỉ lệ chuyên cần (%)
rate = present_count / attendance.shape[1] * 100

# 3. Sinh viên bị cảnh báo (<75%)
warning_idx = np.where(rate < 75)[0]

# 4. Buổi vắng nhiều nhất
absent_count_by_session = (attendance == 0).sum(axis=0)
worst_session = np.argmax(absent_count_by_session)

# 5. Sinh viên đi học đầy đủ
full_attendance = np.where(np.all(attendance == 1, axis=1))[0]

# 6. Sinh viên vắng 2 buổi liên tiếp
two_absent_in_row = np.where(
    np.any((attendance[:, :-1] == 0) & (attendance[:, 1:] == 0), axis=1)
)[0]

# ==========================
# In kết quả
# ==========================
print("Tổng buổi đi học:", present_count)
print("Tỉ lệ chuyên cần (%):", rate)

print("\nSinh viên bị cảnh báo (index):", warning_idx)

print("\nSố buổi vắng theo từng buổi:", absent_count_by_session)
print("Buổi vắng nhiều nhất (index):", worst_session)

print("\nSinh viên đi học đầy đủ:", full_attendance)

print("\nSinh viên vắng 2 buổi liên tiếp:", two_absent_in_row)
