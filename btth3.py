invoice_quantity = int(input("Nhập tổng số lượng hóa đơn: "))
max = 0
for i in range(1,invoice_quantity + 1):
        invoice = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
        if i == 1 :
                min = invoice 
        if invoice > max:
                max = invoice
        if invoice < min:
                min = invoice
print('----------- KẾT QUẢ KIỂM TRA TOÁN CA RIIKKEI STORE ----------')
print("Hóa đơn có giá trị cao nhất: ",max)
print("Hóa đơn có giá trị thấp nhất: ",min)
    