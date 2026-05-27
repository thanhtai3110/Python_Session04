total_revenue = 0 # tổng số doanh thu
date_achieved = 0 # số ngày đạt được mục tiêu
number_day = 8
for i in range(1, number_day):
    revenue = int(input(f"Nhập doanh thu ngày {i}: "))
    total_revenue += revenue 
    if revenue >= 5000000 :
        date_achieved += 1
print('---------- Báo cáo doanh thu tuần RIKKEI STORE -------------')
print("Tổng doanh thu cả tuần: ",total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày: ",total_revenue/number_day, "VND")
print("Số ngày đạt được mục têu (từ 5,000,000 VND trở lên): ",date_achieved, "ngày")