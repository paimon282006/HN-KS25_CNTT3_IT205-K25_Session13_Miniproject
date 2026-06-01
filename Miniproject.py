parking_lot = [
    {"id": 1, "plate": "29A-12345", "type": 1, "entry_time": 8},
    {"id": 2, "plate": "30B-99999", "type": 2, "entry_time": 9},
]

next_id = 3

while True:
    print("\n======= HỆ THỐNG QUẢN LÝ BÃI XE - SMART PARKING =======")
    print("1. Check-in (Thêm xe vào bãi)")
    print("2. Báo cáo tồn kho (Danh sách xe)")
    print("3. Tìm kiếm xe theo biển số")
    print("4. Check-out (Tính phí và cho xe ra)")
    print("5. Thoát chương trình")

    choice = input("Lựa chọn của bạn (1 - 5): ").strip()

    if choice == "1":
        plate = input("Nhập biển số xe: ").strip().upper()
        if plate == "":
            print("Biển số xe không được để trống!")
            continue

        is_duplicate = False
        for index, vehicle in enumerate(parking_lot):
            if vehicle["plate"] == plate:
                is_duplicate = True
                break

        if is_duplicate == True:
            print("Biển số xe đã tồn tại trong bãi!")
            continue

        while True:
            type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if type_input == "1" or type_input == "2":
                vehicle_type = int(type_input)
                break
            print("Loại xe không hợp lệ! Vui lòng nhập lại.")

        while True:
            entry_input = input("Nhập giờ vào bãi (0 - 23): ").strip()
            if entry_input.isdigit():
                entry_time = int(entry_input)
                if 0 <= entry_time <= 23:
                    break
            print("Giờ vào không hợp lệ! Vui lòng nhập lại.")

        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time,
        }
        parking_lot.append(new_vehicle)
        next_id = next_id + 1
        print("Đã thêm xe vào bãi!")

    elif choice == "2":
        if len(parking_lot) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print("-" * 51)
            print(
                f"| {'ID':<5} | {'Biển số xe':<12} | {'Loại xe':<8} | {'Giờ vào':<7} |"
            )
            print("-" * 51)
            for index, vehicle in enumerate(parking_lot):
                type_str = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
                print(
                    f"| {vehicle['id']:<5} | {vehicle['plate']:<12} | {type_str:<8} | {vehicle['entry_time']:<7} |"
                )
            print("-" * 51)

    elif choice == "3":
        search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
        if search_plate == "":
            print("Dữ liệu nhập không được để trống!")
            continue

        tim_thay = False
        vi_tri = -1

        for index, vehicle in enumerate(parking_lot):
            if vehicle["plate"] == search_plate:
                tim_thay = True
                vi_tri = index
                break

        if tim_thay == True:
            print(f"Thông tin chi tiết: {parking_lot[vi_tri]}")
        else:
            print(f"Không tìm thấy biển số {search_plate} trong hệ thống!")

    elif choice == "4":
        exit_plate = input("Nhập biển số xe cần ra: ").strip().upper()
        if exit_plate == "":
            print("Dữ liệu nhập không được để trống!")
            continue

        tim_thay = False
        vi_tri = -1

        for index, vehicle in enumerate(parking_lot):
            if vehicle["plate"] == exit_plate:
                tim_thay = True
                vi_tri = index
                break

        if tim_thay == False:
            print(f"Không tìm thấy biển số {exit_plate} trong hệ thống!")
            continue

        entry_time = parking_lot[vi_tri]["entry_time"]
        exit_input = input("Nhập giờ ra: ").strip()

        if not (exit_input.isdigit() and 0 <= int(exit_input) <= 23):
            print("Giờ ra không hợp lệ!")
            continue

        exit_time = int(exit_input)
        if exit_time < entry_time:
            print("Giờ ra phải sau hoặc bằng giờ vào!")
            continue

        duration = exit_time - entry_time
        if duration == 0:
            duration = 1

        if parking_lot[vi_tri]["type"] == 1:
            fee = duration * 5000
        else:
            fee = duration * 30000

        print(f"Tổng phí phải trả: {fee} VND")

        removed_id = parking_lot[vi_tri]["id"]
        parking_lot.pop(vi_tri)
        print(f"Đã xóa xe ID {removed_id} thành công!")

    elif choice == "5":
        print("Thoát chương trình,tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1 đến 5!")
