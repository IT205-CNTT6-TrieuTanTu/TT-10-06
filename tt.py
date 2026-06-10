
def menu():
    print("Quản lý kho hàng - GROCERY STORE")
    print("1. Xem dánh sách hàng tồn kho")
    print("2. Nhập thêm hàng hóa mới")
    print("3. Cập nhật số lượng tồn kho theo ID")
    print("4. Thoát chương trình")

def show_store(inventory):
    if not inventory:
        print("Danh sách hàng hóa rỗng")
    else:
        print(f"{"ID":<6} | {"NAME":<20}| {"quantity":<10}")
        for item in inventory:
            print(f"{item.get("id"):<6} | {item.get("name"):<20}| {item.get("quantity"):<10}")

def check_validate_input(promt: str, input_type: str = "str"):
    while True:
        user_input = input(promt)
        if not user_input:
            print("Không được để trống! nhập lại")
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Không được nhập nhỏ hơn 0! nhập lại")
                    continue
                return value
        
            except ValueError:
                print("Dữ liệu không hợp lệ! nhập lại")
                continue
        return user_input
    
def add_item(inventory):
    while True:
        id = check_validate_input("Hãy nhập vào id: ","str")
        for item in inventory:
            if item.get("id") == id:
                print("ID không được trùng!")
                break
        else:
            break
        
    name = check_validate_input("Hãy nhập vào tên hàng hóa: ","str")
    quantity = check_validate_input("Hãy nhập vào số lượng tồn kho: ", "int")
    new_item = {"id": id , "name": name , "quantity": quantity}
    inventory.append(new_item)
    print("Thêm hàng hóa vào kho thành công!")


def update_item(inventory):
    if not inventory:
        print("Không có hàng hóa trong danh sách!")
    else:
        find_id = check_validate_input("Nhập vào id muốn cập nhật: ","str")
        for item in inventory:
            if find_id == item.get("id"):
                up_quantity = check_validate_input("Nhập vào số lượng tồn kho mới: ","int")
                item["quantity"] = up_quantity
                print("Cập nhật số lượng thành công!")
                break
        else:
            print(f"Không tìm thấy hàng hóa có mã {find_id}")
            


def main():
    inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]


    while True:
        menu()
        choice = input("Hãy nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                show_store(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_item(inventory)
            case "4":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")



main()