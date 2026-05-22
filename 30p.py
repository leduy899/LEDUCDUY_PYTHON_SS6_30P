""""Cau 1:
Viết chương trình tính tiền mua hàng cho khách.
Yêu cầu người dùng nhập vào Đơn giá của một sản phẩm và Số lượng mua.
Tính Tổng tiền = Đơn giá * Số lượng.
Áp dụng logic khuyến mãi:
Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
Nếu Tổng tiền < 1.000.000, không giảm giá.
In ra màn hình số tiền cuối cùng khách phải thanh toán.
"""
while True:
    try:
        unit_price = float(input("Nhập đơn giá của sản phẩm: "))
        quantity = int(input("Nhập số lượng mua: "))
        if unit_price <= 0 or quantity <= 0:
            print("Đơn giá và số lượng phải là số dương. Vui lòng nhập lại.")
            continue
        break
    except ValueError:
        print("Giá trị không hợp lệ. Vui lòng nhập lại.")
total_price = unit_price * quantity
if total_price >= 1000000:
    total_price *= 0.9  
print(f"Số tiền cuối cùng khách phải thanh toán: {total_price:.2f}")

#Cau 2:
#Mô phỏng chức năng đăng nhập trước khi vào phần mềm. Giả sử mật khẩu đúng được lưu sẵn trong một biến là 123456.
"""Sử dụng vòng lặp để yêu cầu người dùng nhập mật khẩu.
Nếu nhập đúng, in ra "Đăng nhập thành công!" và kết thúc chương trình.
Nếu nhập sai, in ra "Mật khẩu sai, vui lòng nhập lại!".
Ràng buộc: Khách hàng chỉ được phép nhập sai tối đa 3 lần. Nếu quá 3 lần, in ra thông báo "Tài khoản đã bị khóa!" và buộc thoát chương trình."""
correct_password = "123456"
attempts = 0
while attempts < 3:
    password_input = input("Nhập mật khẩu:")
    if password_input == correct_password:
        print("Đăng nhập thành công!")
        break
    else:
        attempts += 1
        print("Mật khẩu sai, vui lòng nhập lại!")
if attempts == 3:
    print("Tài khoản đã bị khóa!")
#Cau 3:
"""Giả sử thủ kho đang kiểm đếm một lô hàng gồm nhiều thùng. Hãy viết chương trình cho phép thủ kho nhập liên tục số lượng sản phẩm của từng thùng vào hệ thống.
Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.
Sử dụng vòng lặp để cho phép người dùng nhập liên tục số lượng của từng thùng.
Quy tắc xử lý:
Nếu nhập vào số âm (< 0): In ra "Số lượng không hợp lệ, bỏ qua thùng này!" (Không cộng dồn).
Nếu nhập vào số 0: Chương trình hiểu là đã kiểm đếm xong và kết thúc quá trình nhập (Sử dụng lệnh break).
Nếu nhập vào số dương (> 0): Cộng dồn số lượng sản phẩm và tăng biến đếm số thùng hàng.
Khi kết thúc vòng lặp, in ra màn hình:
Tổng số thùng hàng hợp lệ đã đếm.
Tổng số lượng sản phẩm thu được.
"""
total_quantity = 0
valid_boxes = 0
while True:
    try:
        quantity = int(input("Nhập số lượng sản phẩm của thùng (nhập 0 để kết thúc): "))
        if quantity < 0:
            print("Số lượng không hợp lệ, bỏ qua thùng này!")
            continue
        elif quantity == 0:
            break
        else:
            total_quantity += quantity
            valid_boxes += 1
    except ValueError:
        print("Giá trị không hợp lệ. Vui lòng nhập lại.")
print(f"Tổng số thùng hàng hợp lệ đã đếm: {valid_boxes}")
print(f"Tổng số lượng sản phẩm thu được: {total_quantity}")
