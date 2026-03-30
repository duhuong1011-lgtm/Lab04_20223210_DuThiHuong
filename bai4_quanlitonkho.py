import numpy as np

# ==========================
# Dữ liệu ban đầu
# ==========================
stock = np.array([35, 8, 12, 5, 40, 18, 7, 22, 9, 15])
min_stock = np.array([20, 15, 15, 10, 25, 20, 12, 18, 12, 15])
price = np.array([30, 25, 28, 22, 35, 20, 18, 24, 19, 21])

print("=== DỮ LIỆU KHO ===")
print("Tồn kho:", stock)
print("Tồn tối thiểu:", min_stock)
print("Giá nhập:", price)

# ==========================
# 1. Mặt hàng thiếu
# ==========================
missing_idx = np.where(stock < min_stock)[0]
print("\n1. Mặt hàng thiếu (index):", missing_idx + 1)

# ==========================
# 2. Số lượng cần nhập thêm
# ==========================
need_import = np.maximum(min_stock - stock, 0)
print("\n2. Số lượng cần nhập thêm:")
print(need_import)

# ==========================
# 3. Chi phí nhập thêm (chỉ tính hàng thiếu)
# ==========================
cost = need_import * price
print("\n3. Chi phí nhập từng mặt hàng:")
print(cost)

# ==========================
# 4. Tổng chi phí nhập
# ==========================
total_cost = cost.sum()
print("\n4. Tổng chi phí nhập:", total_cost)

# ==========================
# 5. Phân loại trạng thái
# ==========================
status = np.where(stock < min_stock, "Thiếu hàng", "Đủ hàng")
print("\n5. Trạng thái từng mặt hàng:")
for i in range(len(status)):
    print(f"Mặt hàng {i+1}: {status[i]}")

# ==========================
# 6. Top 3 thiếu nhiều nhất
# ==========================
top3_shortage = np.argsort(need_import)[::-1][:3]
print("\n6. Top 3 mặt hàng thiếu nhiều nhất:", top3_shortage + 1)

# ==========================
# 7. Giới hạn nhập tối đa 20
# ==========================
limited_need = np.clip(need_import, 0, 20)
print("\n7. Số lượng nhập sau khi giới hạn:")
print(limited_need)

# ==========================
# 8. Tổng chi phí sau giới hạn
# ==========================
limited_total_cost = (limited_need * price).sum()
print("\n8. Tổng chi phí sau giới hạn:", limited_total_cost)

# ==========================
# 9. Nhận xét
# ==========================
print("\n9. NHẬN XÉT:")
print("- Kho có nhiều mặt hàng đang thiếu so với mức tối thiểu.")
print("- Một số mặt hàng thiếu số lượng lớn cần ưu tiên nhập trước.")
print("- Việc giới hạn nhập giúp kiểm soát chi phí hiệu quả.")
print("- Cần theo dõi tồn kho thường xuyên để tránh thiếu hụt.")