list_car = [
    {
    "ma": "XE001",
    "bien_so": "29C-12345 (Tài A)",
    "dinh_muc": 12,
    "tongso_km": 500,
    "tong_nhientieuthu": 65,
    "chiso_tieuhao": 5.0,
    "status": "Tiêu hao cao"
        }
]
#  Hàm Hiển thị danh sách đội xe
def render_car(list_car):
    if list_car == []:
        print("Danh sách phương tiện đang trống")
    else:
        print("---- DANH SÁCH PHƯƠNG TIỆN HIỆN CÓ ----")
        print(f"{'Mã xe':<10} | {'Biển số':<20} | {'Định mức':<10} | {'Số km chạy':<10} | {'Nhiên liệu tiêu thụ':<20} | {'Chênh lệch':<10} | {'Trạng thái'}")
        for car in list_car:
            print("{ma:<10} | {bien_so:<20} | {dinh_muc:<10} | {tongso_km:<10} | {tong_nhientieuthu:<20} | {chiso_tieuhao:<10} | {status}".format_map(car))

# Phân loại hiệu suất tự động
def check_status(check):
    if check < 0:
        return "Tiết kiệm"
    elif check < 2:
        return "Tiêu chuẩn"
    elif check < 8:
        return "Tiêu hao cao"
    else:
        return "Quá tải"

# Bổ sung xe mới vào đội
def add_car(list_car):
    add_ma = input("Nhập vào mã xe: ").strip().upper()
    for car in list_car:
        if car['ma'] == add_ma:
            print("Mã phương tiện không được trùng lặp khi thêm mới vào hệ thống.")
            return
    if not add_ma:
        print("Mã phương tiện không được để trống")
        return
    
    add_bien_so = input("Nhập vào biển số xe \ tài xế: ").strip().upper()
    if not add_bien_so:
        print("Thông tin Biển số xe / Tên tài xế không được để trống.")
        return
    try:
        add_dinh_muc = float(input("Nhập vào định mức: "))
        if not 0 <= add_dinh_muc :
            print("Định mức lý thuyết (Lít/100km) phải là số thực hoặc số nguyên lớn hơn 0.")
            return
    except:
        print("Dữ liệu không hợp lệ")
        return
    try:
        add_tongso_km = float(input("Nhập vào số km ban đầu: "))
        if not 0 <= add_tongso_km :
            print("Số km ban đầu phải là số thực hoặc số nguyên lớn hơn 0.")
            return
    except:
        print("Dữ liệu không hợp lệ")
        return
    try:
        add_tong_nhientieuthu = float(input("Nhập vào nhiên liệu tiêu thụ: "))
        if not 0 <= add_tong_nhientieuthu :
            print("Nhiên liệu tiêu thụ phải là số thực hoặc số nguyên lớn hơn 0.")
            return
    except:
        print("Dữ liệu không hợp lệ")
        return

    tieu_thu_ly_thuyet = (add_tongso_km * add_dinh_muc) / 100
    add_chiso_tieuhao = add_tong_nhientieuthu - tieu_thu_ly_thuyet

    new_car = {
        "ma": add_ma,
        "bien_so": add_bien_so,
        "dinh_muc": add_dinh_muc,
        "tongso_km":add_tongso_km,
        "tong_nhientieuthu": add_tong_nhientieuthu,
        "chiso_tieuhao": add_chiso_tieuhao,
        "status": check_status(add_chiso_tieuhao)
    }

    list_car.append(new_car)
    print("Đã thêm mới xe vào đội thành công")

# hàm Cập nhật nhật ký hành trình
def update_nhat_ky(list_car):
    update_ma = input("Nhập vào mã xe: ").strip().upper()
    for car in list_car:
        if car['ma'] == update_ma:
            try:
                update_dinh_muc = float(input("Nhập vào định mức cập nhật: "))
                if not 0 <= update_dinh_muc :
                    print("Định mức lý thuyết (Lít/100km) phải là số thực hoặc số nguyên lớn hơn 0.")
                    return
            except:
                print("Dữ liệu không hợp lệ")
                return
            try:
                update_tongso_km = float(input("Nhập vào số km ban đầu cập nhât: "))
                if not 0 <= update_tongso_km :
                    print("Số km ban đầu phải là số thực hoặc số nguyên lớn hơn 0.")
                    return
            except:
                print("Dữ liệu không hợp lệ")
                return
            try:
                update_tong_nhientieuthu = float(input("Nhập vào nhiên liệu tiêu thụ cập nhật: "))
                if not 0 <= update_tong_nhientieuthu :
                    print("Nhiên liệu tiêu thụ phải là số thực hoặc số nguyên lớn hơn 0.")
                    return
            except:
                print("Dữ liệu không hợp lệ")
                return
            
            tieu_thu_ly_thuyet = (update_tongso_km * update_dinh_muc) / 100
            update_chiso_tieuhao = update_tong_nhientieuthu - tieu_thu_ly_thuyet

            car['dinh_muc'] = update_dinh_muc
            car['tongso_km '] = update_tongso_km
            car['tong_nhientieuthu'] = update_tong_nhientieuthu
            car['chiso_tieuhao'] = update_chiso_tieuhao
            car['status'] = check_status(update_chiso_tieuhao)

            print("Cập nhật xe thành công")
        else:
            print(f"Không tìm thấy xe có mã {update_ma}")
            return
    if not update_ma:
        print("Mã phương tiện không được để trống")
        return

# hàm Xóa xe khỏi đội quản lý
def remove_car(list_car):
    remove_ma = input("Nhập vào mã xe: ").strip().upper()
    for car in list_car:
        if car['ma'] == remove_ma:
            print("Tìm thấy xe ")
            print("{ma:<10} | {bien_so:<20} | {dinh_muc:<10} | {tongso_km:<10} | {tong_nhientieuthu:<20} | {chiso_tieuhao:<10} | {status}".format_map(car))
            confirm = input("Bạn có chắc muốn xóa phương tiện này khỏi đội xe không? (Y/N): ").strip().upper()
            if confirm == "Y":
                list_car.remove(car)
                print(f"Đã xóa xe có mã {remove_ma} ra khỏi danh sách!")
            else:
                print("Đã hủy thao tác xóa")
        else:
            print(f"Không tìm thấy mã xe {remove_ma} trong hệ thống")
    if not remove_ma:
        print("Mã phương tiện không được để trống")
        return

# Hàm Tìm kiếm phương tiện
def sreach_car(list_car):
    sreach_car = input("Nhập vào tìm kiếm theo mã xe hoặc tìm kiếm theo tên: ").strip().upper()
    found = False
    for car in list_car:
        if car['ma'] == sreach_car:
            found = True
        elif sreach_car in car['bien_so']:
            found = True
        else:
            print("Không tìm thấy xe trong hệ thống")
            break

        print("Đã tìm thấy xe")
        print("{ma:<10} | {bien_so:<20} | {dinh_muc:<10} | {tongso_km:<10} | {tong_nhientieuthu:<20} | {chiso_tieuhao:<10} | {status}".format_map(car))

# Hàm Thống kê hiệu suất hạm đội
def thong_ke(list_car):
    tiet_kiem = 0
    tieu_chuan = 0
    tieu_hao_cao = 0
    qua_tai = 0
    for car in list_car:
        if car['status'] == "Tiết kiệm":
            tiet_kiem += 1
        elif car['status'] == "Tiêu chuẩn":
            tieu_chuan += 1
        elif car['status'] == "Tiêu hao cao":
            tieu_hao_cao += 1
        else: 
            qua_tai += 1
    
    print(f"Số xe thuộc nhóm Tiết kiệm là: {tiet_kiem}")
    print(f"Số xe thuộc nhóm Tiêu chuẩn là: {tieu_chuan}")
    print(f"Số xe thuộc nhóm Tiêu hao cao là: {tieu_hao_cao}")
    print(f"Số xe thuộc nhóm Quá tải / Thất thoát là: {qua_tai}")
def main():
    while True: 
        choice = input("""----- QUẢN LÝ PHƯƠNG TIỆN VÀO ĐỘI -----
1. Hiển thị danh sách đội xe
2. Bổ sung xe mới vào đội
3. Cập nhật ký hành trình
4. Xóa xe khỏi đội quản lý
5. Tìm kiếm phương tiện
6. Thống kê hiệu suất hàm đội 
7. Thoát chương trình
Mời bạn nhập vào lựa chọn: """)
        match choice:
            case "1":
                render_car(list_car)
            case "2":
                add_car(list_car)
            case "3":
                update_nhat_ky(list_car)
            case "4":
                remove_car(list_car)
            case "5":
                sreach_car(list_car)
            case "6":
                thong_ke(list_car)
            case "7":
                print("Cảm ơn bạn đã sử dụng chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()