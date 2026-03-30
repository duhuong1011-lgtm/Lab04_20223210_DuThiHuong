import numpy as np

# ==========================
# 1. Tạo ma trận doanh thu
# ==========================
sales = np.array([
    [120, 150, 130, 140, 160],
    [125, 145, 128, 142, 158],
    [130, 155, 135, 150, 162],
    [135, 160, 140, 152, 168],
    [140, 165, 145, 155, 170],
    [138, 162, 142, 153, 169],
    [145, 170, 150, 160, 175]
])

print("=== MA TRẬN DOANH THU ===")
print(sales)

# Tổng doanh thu theo ngày
daily_total = sales.sum(axis=1)
print("\n1. Tổng doanh thu từng ngày:")
print(daily_total)

# ==========================
# 2. Tổng và trung bình theo sản phẩm
# ==========================
product_total = sales.sum(axis=0)
product_mean = sales.mean(axis=0)

print("\n2. Tổng doanh thu từng sản phẩm:")
print(product_total)

print("\nDoanh thu trung bình từng sản phẩm:")
print(product_mean)

# ==========================
# 3. Ngày cao nhất & SP tốt nhất
# ==========================
best_day = np.argmax(daily_total)
best_product = np.argmax(product_total)

print("\n3. Ngày doanh thu cao nhất: Ngày", best_day + 1)
print("Sản phẩm bán tốt nhất: Sản phẩm", best_product + 1)

# ==========================
# 4. Tăng 8% cho SP2 và SP5
# ==========================
new_sales = sales.astype(float).copy()
new_sales[:, [1, 4]] *= 1.08

print("\n4. Ma trận sau khi tăng 8% (SP2 & SP5):")
print(new_sales)

# ==========================
# 5. So sánh tổng trước & sau
# ==========================
before_total = sales.sum()
after_total = new_sales.sum()

print("\n5. Tổng doanh thu trước:", before_total)
print("Tổng doanh thu sau:", round(after_total, 2))
print("Chênh lệch:", round(after_total - before_total, 2))

# ==========================
# 6. Ngày doanh thu > trung bình
# ==========================
avg_daily = daily_total.mean()
high_days = np.where(daily_total > avg_daily)[0]

print("\n6. Doanh thu trung bình tuần:", round(avg_daily, 2))
print("Các ngày doanh thu cao hơn trung bình:", high_days + 1)

# ==========================
# 7. Sản phẩm ổn định nhất
# ==========================
std_dev = sales.std(axis=0)
stable_product = np.argmin(std_dev)

print("\n7. Độ lệch chuẩn từng sản phẩm:")
print(std_dev)

print("Sản phẩm ổn định nhất: Sản phẩm", stable_product + 1)

# ==========================
# 8. Nhận xét
# ==========================
print("\n8. NHẬN XÉT:")
print("- Doanh thu tăng dần về cuối tuần.")
print("- Sản phẩm", best_product + 1, "bán tốt nhất nên ưu tiên.")
print("- Sau khi tăng 8%, doanh thu tăng rõ rệt.")
print("- Sản phẩm", stable_product + 1, "ổn định nhất nên duy trì lâu dài.")