money = int(input("Nhập số tiền ban đầu: "))
print("--------------- Hóa đơn thanh toán của RIKKEI STORE -------------------------")
if money >= 500000 :
    voucher = money * 0.1

total_money = money - voucher 
print('----- HÓA ĐƠN THANH TOÁN -----------')
print("Số tiền được giảm giá: ",voucher)
print("Số tiền khách chi trả: ",total_money)