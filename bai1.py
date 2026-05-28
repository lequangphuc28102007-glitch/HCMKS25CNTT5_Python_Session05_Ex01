
employee_count = int(input("Nhập số lượng nhân viên: "))

for employee_index in range(1, employee_count + 1):
    
    print(f"\n===== Nhân viên {employee_index} =====")

    employee_name = input("Nhập tên nhân viên: ")

    working_days = int(input("Nhập số ngày làm việc trong tháng: "))


    if working_days < 0 or working_days > 22:
        print("Dữ liệu không hợp lệ")
        continue


    if working_days == 0:
        print(f"{employee_name} nghỉ toàn bộ tháng")


    print("Biểu đồ ngày làm việc:")
    for row in range(1):
        for star in range(working_days):
            print("*", end="")

    print()

    if working_days >= 18:
        print("Đánh giá: Làm việc chăm chỉ")

    elif working_days < 10:
        print("Đánh giá: Làm việc ít")

    else:
        print("Đánh giá: Làm việc bình thường")