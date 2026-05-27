total_bill = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_bill > 500000:
    sale_price = total_bill * 10 / 100
else:
    print("không được giảm giá")
    sale_price = 0

final_price = total_bill - sale_price

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", int(sale_price), "VND")
print("Tổng tiền khách phải trả:", int(final_price), "VND")