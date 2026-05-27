# ==============================
# CHƯƠNG TRÌNH QUẢN LÝ HÓA ĐƠN
# ==============================

tong_doanh_thu = 0
tong_hoa_don = 0
hoa_don_lon = 0

while True:

    tiep_tuc = input("Có muốn nhập hóa đơn không? (C/K): ")

    if tiep_tuc.lower() == "k":
        break

    hoa_don = int(input(f"Khách hàng {tong_hoa_don + 1} - Nhập giá trị hóa đơn: "))

    tong_doanh_thu += hoa_don

    tong_hoa_don += 1

    if hoa_don >= 1000000:
        hoa_don_lon += 1



print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")

print("Tổng số hóa đơn đã xử lý:", tong_hoa_don, "hóa đơn.")

print("Tổng doanh thu ngày hôm nay:",
      f"{tong_doanh_thu:,}", "VND.")

print("Số hóa đơn lớn (>= 1,000,000 VND):",
      hoa_don_lon, "hóa đơn.")

# Tránh lỗi chia cho 0
if tong_hoa_don > 0:
    ty_le = (hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le:.1f}% trên tổng số đơn hàng.")