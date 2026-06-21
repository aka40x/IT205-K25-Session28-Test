import os

class Order:
    def __init__(self, order_id, customer_name, product_name, cost_price, selling_price, quantity, discount):
        self.order_id = order_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.cost_price = cost_price
        self.selling_price = selling_price
        self.quantity = quantity
        self.discount = discount
        self.revenue = 0
        self.profit = 0
        self.profit_type = ""
        self.calculate_revenue()
        self.calculate_profit()
        self.classify_profit()

    def calculate_revenue(self):
        self.revenue = self.selling_price * self.quantity - self.discount

    def calculate_profit(self):
        self.profit = (self.selling_price - self.cost_price) * self.quantity - self.discount

    def classify_profit(self):
        if self.profit < 5000000:
            self.profit_type = "Kem"
        elif self.profit < 20000000:
            self.profit_type = "Trung binh"
        elif self.profit < 50000000:
            self.profit_type = "Tot"
        else:
            self.profit_type = "Xuat sac"

    def to_line(self):
        return f"{self.order_id}|{self.customer_name}|{self.product_name}|{self.cost_price}|{self.selling_price}|{self.quantity}|{self.discount}"


class OrderManager:
    def __init__(self):
        self.orders = []

    def find_order(self, order_id):
        for o in self.orders:
            if o.order_id == order_id:
                return o
        return None

    def add_order(self):
        order_id = input("Nhap ma don: ").strip()
        if order_id == "":
            print("Ma don khong duoc rong!")
            return
        if self.find_order(order_id) != None:
            print("Ma don da ton tai!")
            return

        customer_name = input("Nhap ten khach hang: ").strip()
        if customer_name == "":
            print("Ten khach hang khong duoc rong!")
            return

        product_name = input("Nhap ten san pham: ").strip()
        if product_name == "":
            print("Ten san pham khong duoc rong!")
            return

        try:
            cost_price = float(input("Nhap gia von: "))
            selling_price = float(input("Nhap gia ban: "))
            quantity = int(input("Nhap so luong: "))
            discount = float(input("Nhap giam gia: "))
        except:
            print("Du lieu nhap khong hop le!")
            return

        if cost_price < 0:
            print("Gia von phai >= 0!")
            return
        if selling_price < cost_price:
            print("Gia ban phai >= gia von!")
            return
        if quantity < 1 or quantity > 10000:
            print("So luong phai tu 1 den 10000!")
            return
        if discount < 0:
            print("Giam gia phai >= 0!")
            return

        new_order = Order(order_id, customer_name, product_name, cost_price, selling_price, quantity, discount)
        self.orders.append(new_order)
        print("Them don hang thanh cong!")

    def show_all(self):
        if len(self.orders) == 0:
            print("Danh sach don hang dang rong!")
            return

        print(f"{'Ma don':<10}{'Khach hang':<15}{'San pham':<15}{'Gia von':<12}{'Gia ban':<12}{'SL':<6}{'Giam gia':<10}{'Doanh thu':<14}{'Loi nhuan':<14}{'Xep loai':<10}")
        for o in self.orders:
            print(f"{o.order_id:<10}{o.customer_name:<15}{o.product_name:<15}{o.cost_price:<12}{o.selling_price:<12}{o.quantity:<6}{o.discount:<10}{o.revenue:<14}{o.profit:<14}{o.profit_type:<10}")

    def update_order(self):
        order_id = input("Nhap ma don hang can cap nhat: ").strip()
        order = self.find_order(order_id)
        if order == None:
            print("Khong tim thay don hang!")
            return

        try:
            cost_price = float(input("Nhap gia von moi: "))
            selling_price = float(input("Nhap gia ban moi: "))
            quantity = int(input("Nhap so luong moi: "))
            discount = float(input("Nhap giam gia moi: "))
        except:
            print("Du lieu nhap khong hop le!")
            return

        if cost_price < 0:
            print("Gia von phai >= 0!")
            return
        if selling_price < cost_price:
            print("Gia ban phai >= gia von!")
            return
        if quantity < 1 or quantity > 10000:
            print("So luong phai tu 1 den 10000!")
            return
        if discount < 0:
            print("Giam gia phai >= 0!")
            return

        order.cost_price = cost_price
        order.selling_price = selling_price
        order.quantity = quantity
        order.discount = discount
        order.calculate_revenue()
        order.calculate_profit()
        order.classify_profit()
        print("Cap nhat don hang thanh cong!")

    def delete_order(self):
        order_id = input("Nhap ma don hang can xoa: ").strip()
        order = self.find_order(order_id)
        if order == None:
            print("Khong tim thay don hang!")
            return

        confirm = input("Ban co chac muon xoa? (Y/N): ").strip().upper()
        if confirm == "Y":
            self.orders.remove(order)
            print("Xoa don hang thanh cong!")
        else:
            print("Da huy xoa don hang!")

    def search_order(self):
        keyword = input("Nhap ten khach hang hoac ten san pham can tim: ").strip().lower()
        result = []
        for o in self.orders:
            if keyword in o.customer_name.lower() or keyword in o.product_name.lower():
                result.append(o)

        if len(result) == 0:
            print("Khong tim thay don hang nao!")
            return

        print(f"{'Ma don':<10}{'Khach hang':<15}{'San pham':<15}{'Gia von':<12}{'Gia ban':<12}{'SL':<6}{'Giam gia':<10}{'Doanh thu':<14}{'Loi nhuan':<14}{'Xep loai':<10}")
        for o in result:
            print(f"{o.order_id:<10}{o.customer_name:<15}{o.product_name:<15}{o.cost_price:<12}{o.selling_price:<12}{o.quantity:<6}{o.discount:<10}{o.revenue:<14}{o.profit:<14}{o.profit_type:<10}")

    def sort_orders(self):
        if len(self.orders) == 0:
            print("Danh sach don hang dang rong!")
            return

        while True:
            print("1. Theo doanh thu tang dan")
            print("2. Theo doanh thu giam dan")
            print("3. Theo loi nhuan tang dan")
            print("4. Theo loi nhuan giam dan")
            print("5. Thoat sap xep")
            choice = input("Nhap lua chon: ").strip()

            if choice == "1":
                self.orders.sort(key=lambda o: o.revenue)
                self.show_all()
            elif choice == "2":
                self.orders.sort(key=lambda o: o.revenue, reverse=True)
                self.show_all()
            elif choice == "3":
                self.orders.sort(key=lambda o: o.profit)
                self.show_all()
            elif choice == "4":
                self.orders.sort(key=lambda o: o.profit, reverse=True)
                self.show_all()
            elif choice == "5":
                break
            else:
                print("Lua chon khong hop le!")

    def statistics(self):
        if len(self.orders) == 0:
            print("Danh sach don hang dang rong!")
            return

        total_revenue = sum(o.revenue for o in self.orders)
        total_profit = sum(o.profit for o in self.orders)

        max_order = self.orders[0]
        min_order = self.orders[0]
        for o in self.orders:
            if o.profit > max_order.profit:
                max_order = o
            if o.profit < min_order.profit:
                min_order = o

        count_kem = 0
        count_trungbinh = 0
        count_tot = 0
        count_xuatsac = 0
        for o in self.orders:
            if o.profit_type == "Kem":
                count_kem += 1
            elif o.profit_type == "Trung binh":
                count_trungbinh += 1
            elif o.profit_type == "Tot":
                count_tot += 1
            else:
                count_xuatsac += 1

        print("Tong doanh thu:", total_revenue)
        print("Tong loi nhuan:", total_profit)
        print("Don hang loi nhuan cao nhat:", max_order.order_id, "-", max_order.profit)
        print("Don hang loi nhuan thap nhat:", min_order.order_id, "-", min_order.profit)
        print("So luong don hang muc Kem:", count_kem)
        print("So luong don hang muc Trung binh:", count_trungbinh)
        print("So luong don hang muc Tot:", count_tot)
        print("So luong don hang muc Xuat sac:", count_xuatsac)

    def save_to_file(self, filename="orders.txt"):
        f = open(filename, "w", encoding="utf-8")
        for o in self.orders:
            f.write(o.to_line() + "\n")
        f.close()

    def load_from_file(self, filename="orders.txt"):
        if not os.path.exists(filename):
            return
        f = open(filename, "r", encoding="utf-8")
        lines = f.readlines()
        f.close()
        for line in lines:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            order_id = parts[0]
            customer_name = parts[1]
            product_name = parts[2]
            cost_price = float(parts[3])
            selling_price = float(parts[4])
            quantity = int(parts[5])
            discount = float(parts[6])
            new_order = Order(order_id, customer_name, product_name, cost_price, selling_price, quantity, discount)
            self.orders.append(new_order)


def main():
    manager = OrderManager()
    manager.load_from_file()

    while True:
        print("================ MENU ================")
        print("1. Hien thi danh sach don hang")
        print("2. Them don hang moi")
        print("3. Cap nhat don hang")
        print("4. Xoa don hang")
        print("5. Tim kiem don hang")
        print("6. Sap xep don hang")
        print("7. Thong ke loi nhuan")
        print("0. Thoat")
        print("=====================================")
        choice = input("Nhap lua chon cua ban: ").strip()

        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_order()
        elif choice == "3":
            manager.update_order()
        elif choice == "4":
            manager.delete_order()
        elif choice == "5":
            manager.search_order()
        elif choice == "6":
            manager.sort_orders()
        elif choice == "7":
            manager.statistics()
        elif choice == "0":
            manager.save_to_file()
            print("Cam on ban da su dung he thong quan ly don hang!")
            break
        else:
            print("Lua chon khong hop le, vui long thu lai!")


if __name__ == "__main__":
    main()