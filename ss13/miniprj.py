parking_list = []
next_id = 1

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BÃI XE =====")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    match choice:
        case "1":
            plate = input("Nhập biển số xe: ")

            while plate == "":
                print("Biển số không được để trống!")
                plate = input("Nhập lại biển số: ")

            duplicated = False
            for car in parking_list:
                if car["plate"] == plate:
                    duplicated = True
                    break

            if duplicated:
                print("Biển số đã tồn tại trong bãi!")
            else:
                vehicle_type = input(
                    "Loại xe (1-Xe máy, 2-Ô tô): "
                )

                while vehicle_type not in ["1", "2"]:
                    print("Loại xe không hợp lệ!")
                    vehicle_type = input(
                        "Nhập lại (1-Xe máy, 2-Ô tô): "
                    ).strip()

                entry_time = input("Nhập giờ vào: ")

                while entry_time == "":
                    print("ERR-01: Giờ vào không được để trống!")
                    entry_time = input("Nhập lại giờ vào: ")

                car = {
                    "id": next_id,
                    "plate": plate,
                    "type": "Xe máy" if vehicle_type == "1" else "Ô tô",
                    "entry_time": int(entry_time)
                }

                parking_list.append(car)
                next_id += 1

                print("Check-in thành công!")
        case "2":
            if len(parking_list) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                print("\nDANH SÁCH XE TRONG BÃI")
                print("-" * 55)

                print(
                    f"{'ID':<5}"
                    f"{'BIỂN SỐ':<15}"
                    f"{'LOẠI XE':<15}"
                    f"{'GIỜ VÀO':<10}"
                )

                print("-" * 55)

                for car in parking_list:
                    print(
                        f"{car['id']:<5}"
                        f"{car['plate']:<15}"
                        f"{car['type']:<15}"
                        f"{car['entry_time']:<10}"
                    )
        case "3":

            plate = input("Nhập biển số cần tìm: ")

            found = False

            for car in parking_list:
                if car["plate"].lower() == plate:
                    print("\nThông tin xe:")
                    print(car)
                    found = True
                    break

            if not found:
                print("Không tìm thấy xe!")

        case "4":

            plate = input("Nhập biển số xe: ")

            found = False

            for car in parking_list:

                if car["plate"].lower() == plate:

                    found = True

                    exit_time = input("Nhập giờ ra: ")

                    while exit_time == "":
                        print("Giờ ra không được để trống!")
                        exit_time = input("Nhập lại giờ ra: ")

                    exit_time = int(exit_time)

                    while exit_time < car["entry_time"]:
                        print(
                            "[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!"
                        )

                        exit_time = int(
                            input("Nhập lại giờ ra: ")
                        )

                    duration = exit_time - car["entry_time"]

                    if car["type"] == "Xe máy":
                        fee = duration * 5000
                    else:
                        fee = duration * 10000

                    print("\n===== HÓA ĐƠN =====")
                    print("Biển số:", car["plate"])
                    print("Loại xe:", car["type"])
                    print("Giờ vào:", car["entry_time"])
                    print("Giờ ra:", exit_time)
                    print("Phí gửi xe:", fee, "VNĐ")

                    parking_list.remove(car)

                    print("Check-out thành công!")
                    break

            if not found:
                print(" Không tìm thấy xe!")
        case "5":
            print("Đã thoát chương trình.")
            break
        case _:
            print("Chức năng không hợp lệ!")