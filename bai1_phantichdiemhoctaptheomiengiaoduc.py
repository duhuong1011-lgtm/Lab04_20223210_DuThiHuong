#Bài 1 – Phân tích điểm học phần theo miền Giáo dục
import numpy as np

# 1. Tạo ma trận điểm
scores = np.array([
    [8.0, 7.5, 8.5, 7.0],
    [6.5, 6.0, 7.0, 6.5],
    [9.0, 8.5, 9.0, 8.5],
    [5.0, 5.5, 6.0, 5.5],
    [7.5, 7.0, 8.0, 7.5],
    [4.5, 5.0, 5.5, 5.0],
    [8.5, 9.0, 8.0, 9.0],
    [6.0, 6.5, 6.0, 6.5],
    [7.0, 7.5, 7.0, 8.0],
    [9.5, 9.0, 9.5, 9.0]
])

print("1. Ma trận điểm (10 sinh viên × 4 cột điểm):")
print(scores)
print(f"Shape: {scores.shape}")
print(f"Number of dimensions (ndim): {scores.ndim}")
print(f"Data type (dtype): {scores.dtype}\n")

# 2. Tính điểm tổng kết theo trọng số
weights = np.array([0.1, 0.2, 0.3, 0.4])  # 10% CC, 20% GK, 30% TH, 40% CK
final_score = scores @ weights

print("2. Điểm tổng kết của 10 sinh viên:")
for i, score in enumerate(final_score, 1):
    print(f"Sinh viên {i}: {score:.2f}")

# 3. Xếp loại sinh viên (A, B, C, D)
def classify(score):
    if score >= 8.5:
        return "A"
    elif score >= 7.0:
        return "B"
    elif score >= 5.5:
        return "C"
    else:
        return "D"

grades = np.array([classify(score) for score in final_score])

print("\n3. Xếp loại:")
for i in range(10):
    print(f"Sinh viên {i+1}: {final_score[i]:.2f} → {grades[i]}")

# 4. Sinh viên có điểm tổng kết cao nhất và thấp nhất
max_idx = np.argmax(final_score)
min_idx = np.argmin(final_score)

print(f"\n4. Sinh viên có điểm cao nhất: Sinh viên {max_idx+1} với {final_score[max_idx]:.2f}")
print(f"   Sinh viên có điểm thấp nhất: Sinh viên {min_idx+1} với {final_score[min_idx]:.2f}")

# 5. Lọc sinh viên có điểm tổng kết từ 7.0 trở lên
good_students = np.where(final_score >= 7.0)[0]
print(f"\n5. Sinh viên có điểm tổng kết >= 7.0: {len(good_students)} sinh viên")
print("   Mã sinh viên:", good_students + 1)
print("   Điểm:", final_score[good_students].round(2))

# 6. Phát hiện sinh viên có ít nhất một thành phần điểm dưới 5.0
low_component = np.any(scores < 5.0, axis=1)
print(f"\n6. Sinh viên có ít nhất một điểm dưới 5.0: {np.sum(low_component)} sinh viên")
print("   Mã sinh viên:", np.where(low_component)[0] + 1)

# 7. Sắp xếp điểm tổng kết giảm dần và lấy 3 sinh viên đứng đầu
rank_idx = np.argsort(final_score)[::-1]
top3_idx = rank_idx[:3]

print("\n7. Top 3 sinh viên có điểm tổng kết cao nhất:")
for rank, idx in enumerate(top3_idx, 1):
    print(f"   Top {rank}: Sinh viên {idx+1} - Điểm: {final_score[idx]:.2f}")

# 8. Chuẩn hóa cột điểm cuối kỳ theo Z-score
final_exam = scores[:, 3]
z_final_exam = (final_exam - final_exam.mean()) / final_exam.std(ddof=0)

print("\n8. Z-score của điểm cuối kỳ:")
for i, z in enumerate(z_final_exam, 1):
    print(f"Sinh viên {i}: {z:.3f}")

print(f"\nNhận xét: Điểm cuối kỳ có độ phân hóa trung bình (std = {final_exam.std(ddof=0):.2f}).")
print("   Có sinh viên có Z-score khá cao (+1.5 ~ +2.0), cho thấy có sự chênh lệch rõ rệt giữa các sinh viên.")