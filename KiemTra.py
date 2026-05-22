# Câu 1:
price = int(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lượng mua sản phẩm: "))

total_price = price * quantity

if total_price >= 1000000:
    total_price = total_price * 0.9
elif total_price < 1000000:
    total_price = total_price

print(f"Số tiền cuối cùng khách cần thanh toán là: {total_price} VNĐ")

# Câu 2
password = 123456
max_try = 3
for login in range (1,max_try + 1):
    insert_password = int(input("Nhập mật khẩu đăng nhập của bạn: "))
    if insert_password == password:
        print("Đăng nhập thành công!")
        break
    elif insert_password != password:
        print("Mật khẩu sai, vui lòng nhập lại!")
if login == max_try:
    print("Tài khoản đã bị khóa!")
    
# Câu 3
container = int(input("Nhập số thùng hàng bạn cần: "))
total_quantity = 0
box_legal = 0
for number_box in range (1,container + 1):
    box_quantity = int(input("Nhập số lượng cho thùng hàng của bạn: "))
    if box_quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif box_quantity == 0:
        break
    elif box_quantity > 0:
        total_quantity = total_quantity + box_quantity
        box_legal = box_legal + 1
        
print(f"Tổng số thùng hàng hợp lệ: {box_legal}. Tổng số lượng sản phẩm thu được là: {total_quantity}")