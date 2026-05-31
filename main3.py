raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn (1-4): ")

    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_data)

    elif choice == "2":
        records = raw_data.strip().split("|")
        employees = []
        for rec in records:
            fields = rec.strip().split(";")
            if len(fields) == 4:
                emp_id = fields[0].strip().upper()
                name = fields[1].strip().title()
                phone = fields[2].strip().replace("-", "")
                dept = fields[3].strip().upper()

                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"

                employees.append((emp_id, name, phone, dept))

        print(f"{'ID':<10}{'Name':<20}{'Phone':<20}{'Dept':<10}")
        print("-"*60)
        for emp in employees:
            print(f"{emp[0]:<10}{emp[1]:<20}{emp[2]:<20}{emp[3]:<10}")

    elif choice == "3":
        emp_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        found = False
        records = raw_data.strip().split("|")
        for rec in records:
            fields = rec.strip().split(";")
            if len(fields) == 4:
                emp_id_data = fields[0].strip().upper()
                name = fields[1].strip().title()
                phone = fields[2].strip().replace("-", "")
                dept = fields[3].strip().upper()

                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"

                if emp_id == emp_id_data:
                    print("Thông tin nhân viên:")
                    print(f"ID: {emp_id_data}")
                    print(f"Họ tên: {name}")
                    print(f"SĐT: {phone}")
                    print(f"Phòng ban: {dept}")
                    found = True
                    break
        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
