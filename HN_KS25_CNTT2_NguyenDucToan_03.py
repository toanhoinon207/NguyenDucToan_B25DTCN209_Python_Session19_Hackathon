list_customer = [{"customer_id": "KH001", "name": "Tran Minh Cuong", "phone": "0987654321", "amount": 12500000, "buy": 5, "rate": 5, "rank": "Vàng"}]

def find_customer(list, id):
    for index, customer in enumerate(list):
        if customer['customer_id'] == id:
            return index
    return -1

def get_rank(amount):
    if amount >= 30000000:
        return "Kim cương"
    elif amount >= 15000000:
        return "Vàng"
    elif amount >= 5000000:
        return "Bạc"
    else:
        return "Đồng"
    
def get_rate(amount):
    if amount >= 30000000:
        return 10
    elif amount >= 15000000:
        return 5
    elif amount >= 5000000:
        return 2
    else:
        return 0
    
def validatione_number(number):
    if number >= 0:
        return True
    return False

def find_customer_by_name(list, name):
    result = []
    for customer in list:
        if name.lower() in customer["name"].lower():
            result.append(customer)
    return result

def display_customer(list):
    if len(list) == 0:
        print("\nDanh sách khách hàng hiện đang trống!")
        return
    print("\n--- DANH SÁCH KHÁCH HÀNG ---")
    print("-----------------------------------------------------------------------------------------------------------")
    print(f"{'Mã KH':<5} | {'Họ tên':<15} | {'Số điện thoại':<13} | {'Tổng chi tiêu':<13} | {'Số lần mua':<10} | {'Tỉ lệ chiết khấu':<16} | Hạng thành viên")
    print("-----------------------------------------------------------------------------------------------------------")
    for customer in list:
        print(f"{customer['customer_id']:<5} | {customer['name']:<15} | {customer['phone']:<13} | {customer['amount']:<13.1f} | {customer['buy']:<10} | {customer['rate']}{'%':<15} | {customer['rank']}")
    print("-----------------------------------------------------------------------------------------------------------")

def add_customer(list):
    while True:
        add_id = input("\nNhập mã KH mới: ").strip().upper()
        if add_id == "":
            print("Mã KH không được để trống!")
            continue
        index = find_customer(list, add_id)
        if index != -1:
            print(f"Mã KH {add_id} đã tồn tại!")
            continue
        break
    while True:
        name = input("Nhập họ và tên KH: ").strip().title()
        if name == "":
            print("Họ và tên KH không được để trống!")
            continue
        break
    while True:
        phone = input("Nhập số điện thoại KH: ").strip()
        if not phone.isdigit():
            print("Số điện thoạt không được chứa chữ cái!")
            continue
        break
    while True:
        amount = float(input("Nhập tổng chi tiêu tích lũy: "))
        if not validatione_number(amount):
            print("Tổng chi tiêu tích lũy phải là số lớn hơn hoặc bằng 0!")
            continue
        break
    while True:
        buy = int(input("Nhập số lần mua hàng: "))
        if not validatione_number(buy):
            print("Số lần mua hàng phải là số nguyên lớn hơn hoặc bằng 0!")
            continue
        break
    rate = get_rate(amount)
    rank = get_rank(amount)
    new_customer = {
        "customer_id": add_id,
        "name": name,
        "phone": phone,
        "amount": amount,
        "buy": buy,
        "rate": rate,
        "rank": rank
    }
    list.append(new_customer)
    print(f"Đã đăng ký KH {add_id} thành công!")

def update_customer(list):
    while True:
        update_id = input("\nNhập mã KH cần cập nhật: ").strip().upper()
        if update_id == "":
            print("Mã KH không được để trống!")
            continue
        index = find_customer(list, update_id)
        if index == -1:
            print(f"Mã KH {update_id} không tồn tại!")
            continue
        break
    while True:
        phone = input("Nhập số diện thoại KH: ").strip()
        if not phone.isdigit():
            print("Số điện thoạt không được chứa chữ cái!")
            continue
        break
    while True:
        amount = float(input("Nhập tổng chi tiêu tích lũy: "))
        if not validatione_number(amount):
            print("Tổng chi tiêu tích lũy phải là số lớn hơn hoặc bằng 0!")
            continue
        break
    while True:
        buy = int(input("Nhập số lần mua hàng: "))
        if not validatione_number(buy):
            print("Số lần mua hàng phải là số nguyên lớn hơn hoặc bằng 0!")
            continue
        break
    rate = get_rate(amount)
    rank = get_rank(amount)
    list[index]['phone'] = phone
    list[index]['amount'] = amount
    list[index]['buy'] = buy
    list[index]['rate'] = rate
    list[index]['rank'] = rank
    print(f"Đã cập nhật KH {update_id} thành công!")

def delete_customer(list):
    while True:
        delete_id = input("\nNhập mã KH muốn xóa: ").strip().upper()
        if delete_id == "":
            print("Mã KH không được để trống!")
            continue
        index = find_customer(list, delete_id)
        if index == -1:
            print(f"Mã KH {delete_id} không tồn tại!")
            continue
        break
    confirm = input("Bạn có chắc muốn xóa khách hàng này khỏi hệ thống không? (Y/N): ").strip().upper()
    if confirm == "Y":
        list.remove(list[index])
        print(f"Đã xóa KH {delete_id} thành công!")
    else:
        return
    
def search_customer(list):
    while True:
        print("""
=== TÌM KIẾM KHÁCH HÀNH ===
1. Tìm theo mã KH
2. Tìm theo tên
""")
        try:
            choose = int(input("Nhập lựa chọn: "))
            if choose == 1:
                while True:
                    search_id  = input("\nNhập mã KH cần tìm kiếm: ").strip().upper()
                    if search_id == "":
                        print("Mã KH không được để trống!")
                        continue
                    index = find_customer(list, search_id)
                    if index == -1:
                        print(f"Mã KH {search_id} không tồn tại!")
                        continue
                    break
                print("\n--- THÔNG TIN KHÁCH HÀNG ---")
                print("-----------------------------------------------------------------------------------------------------------")
                print(f"{'Mã KH':<5} | {'Họ tên':<15} | {'Số điện thoại':<13} | {'Tổng chi tiêu':<13} | {'Số lần mua':<10} | {'Tỉ lệ chiết khấu':<16} | Hạng thành viên")
                print("-----------------------------------------------------------------------------------------------------------")
                print(f"{list[index]['customer_id']:<5} | {list[index]['name']:<15} | {list[index]['phone']:<13} | {list[index]['amount']:<13.1f} | {list[index]['buy']:<10} | {list[index]['rate']}{'%':<16} | {list[index]['rank']}")
                print("-----------------------------------------------------------------------------------------------------------")
                break
            elif choose == 2:
                while True:
                    name = input("\nNhập tên KH cần tìm kiếm: ").strip()
                    if name == "":
                        print("Tên KH không được để trống!")
                        continue
                    result = find_customer_by_name(list, name)
                    if len(result) == 0:
                        print("Tên KH không tồn tại!")
                        continue
                    break
                print("\n--- THÔNG TIN KHÁCH HÀNG ---")
                print("-----------------------------------------------------------------------------------------------------------")
                print(f"{'Mã KH':<5} | {'Họ tên':<15} | {'Số điện thoại':<13} | {'Tổng chi tiêu':<13} | {'Số lần mua':<10} | {'Tỉ lệ chiết khấu':<16} | Hạng thành viên")
                print("-----------------------------------------------------------------------------------------------------------")
                for customer in result:
                    print(f"{customer['customer_id']:<5} | {customer['name']:<15} | {customer['phone']:<13} | {customer['amount']:<13.1f} | {customer['buy']:<10} | {customer['rate']}{'%':<15} | {customer['rank']}")
                print("-----------------------------------------------------------------------------------------------------------")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

def count_rank(list):
    diamond = 0
    gold = 0
    silver = 0
    copper = 0
    for customer in list:
        if customer['rank'] == "Kim cương":
            diamond += 1
        elif customer['rank'] == "Vàng":
            gold += 1
        elif customer['rank'] == "Bạc":
            silver += 1
        else:
            copper += 1
    print("\n--- THỐNG KÊ PHÂN HẠNG THÀNH VIÊN ---")
    print(f"Kim cương: {diamond} KH")
    print(f"Vàng: {gold} KH")
    print(f"Bạc: {silver} KH")
    print(f"Đồng: {copper} KH")

def main():
    while True:
        print("""
=== QUẢN LÝ DANH SÁCH KHÁCH HÀNG ===
1. Hiển thị danh sách khách hàng
2. Đăng ký khách hàng mới
3. Cập nhật thông tin giao dịch
4. Xóa dữ liệu khách hàng
5. Tìm kiếm khách hàng
6. Thống kê phân hạng thành viên
7. Thoát chương trình""")
        try:
            choice = int(input("Nhập lựa chọn(1-7): "))
            if choice == 1:
                display_customer(list_customer)
            elif choice == 2:
                add_customer(list_customer)
            elif choice == 3:
                update_customer(list_customer)
            elif choice == 4:
                delete_customer(list_customer)
            elif choice == 5:
                search_customer(list_customer)
            elif choice == 6:
                count_rank(list_customer)
            elif choice == 7:
                print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()