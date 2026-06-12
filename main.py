def hien_thi_don_hang(orders):
    if not orders:
        print("Danh sach trong.")
        return
    print(f"{'ID':<10} | {'Ten Dai Ly':<25} | {'Gia Tri (VND)':<15} | {'Trang Thai':<10}")
    print("-" * 69)
    for order in orders:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:<15} | {order['status']:<10}")

def them_don_hang(orders):
    while True:
        id_input = input("Nhap Ma don hang: ").strip()
        if id_input:
            break
    
    for order in orders:
        if order['id'] == id_input:
            print("ERR-01: Ma don hang da ton tai.")
            return

    while True:
        name_input = input("Nhap Ten dai ly: ").strip()
        if name_input:
            break

    while True:
        price_input = input("Nhap Gia tri don hang: ").strip()
        if not price_input:
            continue
        try:
            price = int(price_input)
            if price > 0:
                break
            else:
                print("Gia tri don hang phai lon hon 0.")
        except ValueError:
            print("Vui long nhap so nguyen hop le.")

    orders.append({'id': id_input, 'name': name_input, 'price': price, 'status': 'Unpaid'})
    print("Them don hang thanh cong.")

def cap_nhat_trang_thai(orders):
    id_input = input("Nhap ma don hang can cap nhat: ").strip()
    for order in orders:
        if order['id'] == id_input:
            if order['status'] == 'Unpaid':
                order['status'] = 'Paid'
                print("Cap nhat trang thai thanh cong.")
            else:
                print("ERR-04: Don hang da duoc thanh toan tu truoc.")
            return
    print("ERR-03: Khong tim thay ma don hang.")

def tinh_doanh_thu(orders):
    total_revenue = 0
    for order in orders:
        if order['status'] == 'Paid':
            total_revenue += order['price']
            
    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0
        
    discount_amount = int((total_revenue * discount_percent) / 100)
    return (total_revenue, discount_percent, discount_amount)

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]
    
    while True:
        print("\n--- MENU ---")
        print("1. Xem danh sach don hang hien co")
        print("2. Tao moi don hang dai ly")
        print("3. Cap nhat trang thai thanh toan")
        print("4. Tinh tong doanh thu & Chiet khau")
        print("5. Thoat chuong trinh")
        
        choice_input = input("Chon chuc nang (1-5): ").strip()
        try:
            choice = int(choice_input)
        except ValueError:
            print("Loi: Vui long nhap so tu 1 den 5.")
            continue
            
        if choice == 1:
            hien_thi_don_hang(orders)
        elif choice == 2:
            them_don_hang(orders)
        elif choice == 3:
            cap_nhat_trang_thai(orders)
        elif choice == 4:
            total, percent, amount = tinh_doanh_thu(orders)
            print(f"Tong doanh thu: {total} VND")
            print(f"Phan tram chiet khau: {percent}%")
            print(f"Tien chiet khau: {amount} VND")
        elif choice == 5:
            print("Chuong trinh ket thuc. Chao tam biet!")
            break
        else:
            print("Vui long chon so tu 1 den 5.")

if __name__ == "__main__":
    main()