

while True:
    # 1. Nhập số lượng nhân viên
    num_employees = int(input("Nhập số lượng nhân viên cần quản lý: "))
    
    print(f"Bắt đầu nhập thông tin cho {num_employees} nhân viên:")
    
    # 2. Nhập thông tin từng nhân viên
    for i in range(1, num_employees + 1):
        print(f"Nhân viên thứ {i}/{num_employees}")
        full_name = input("Nhập tên nhân viên: ").strip()
        
        # Nhập số ngày đi làm 
        while True:
                working_days = int(input("  Nhập số ngày đi làm: "))
                if working_days < 0:
                    print(" Số ngày không được âm. Vui lòng nhập lại!")
                    continue
                break
           
        # 3. Hiển thị thông tin vừa nhập

        print(f" Thông tin nhân viên {i}")
        print(f"Tên nhân viên   : {full_name}")
        print(f"Số ngày đi làm  : {working_days} ngày")
        
        # 4. Đánh giá chuyên cần
        if working_days < 20:
            print("Đánh giá chuyên cần: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá chuyên cần: Nhân viên chuyên cần tốt")
        

    # 5. Hỏi tiếp tục hay kết thúc
 
    choice = input("Bạn có muốn tiếp tục chương trình không? (y/n): ").strip()
    
    if choice == 'n' or choice == 'no':
        print(" Chương trình đã kết thúc. Cảm ơn bạn đã sử dụng!")
        break
    elif choice == 'y' or choice == 'yes':
        print(" Chương trình sẽ khởi động lại...")
        continue
    else:
        print("Lựa chọn không hợp lệ. Chương trình sẽ kết thúc.")
        break