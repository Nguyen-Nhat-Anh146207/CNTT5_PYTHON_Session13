employee = [
    {"id": 101, "name":" Nguyen Van A", "salary": 10.0},
    {"id": 102, "name": "Le Thi B", "salary": 15.5}
]
while True:
    choice = input("""
QUẢN LÝ NHÂN SỰ - STAFF MANAGER
1.  Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiếm nhân viên( theo mã )
4. Xoá nhân viên khỏi hệ thống
5. Thoát chương trình
Nhập lựa chọn:""")
    if not choice.isdigit():
        print("Yêu cầu nhập số")
        continue
    choice = int(choice)
    match choice:
        case 1 :
            new_name = input("Nhập tên nhân viên mới:").strip().title()
            if new_name == " ":
                print("Tên nhân viên không được để trống !")
                continue
            while True :
                new_salary = float(input("Nhập lương nhân viên mới :")) 
                if new_salary < 0 or new_salary == " " :
                    print("Mức lương không hợp lệ !")
                    continue
                else :
                    break
            new_staff = {
                'id' : len(employee) + 1,
                'staff_name' : new_name ,
                'salary' : new_salary 
            }

            employee.append(new_staff)
            print(f"Thêm nhân viên mới thành công ! ID : {new_staff['id']}")
        case 2: 
            if len(employee) == 0:
                print("Chưa có dữ liệu nhân sự")
            else: 
                print(f"ID:{employee['id']} | NAME : {employee['name']} | SALARY : {employee['salary']}")
        
        case 5:
            print("Thoát chương trình ")
            break
        case _:
            print("Yêu cầu nhập lại từ 1 - 5!")