raw_input = "   nGuyen vaN aN  ;  2004   "

parts_input = raw_input.split(";")
name = parts_input[0].strip().title()
age = 2026 - int(parts_input[1].strip())

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("  1. Hiển thị chuỗi dữ liệu gốc")
    print("  2. Chuẩn hóa Họ tên và tính Tuổi")
    print("  3. Tạo Mã ID và Email tự động")
    print("  4. Thoát chương trình")
    print("=====================================\n")

    user_choose_str = input("Nhập lựa chọn của bạn (1-4):")
    if not user_choose_str.isdigit():
        print("Sai định dạng. Vui lòng nhập lại!")
        continue
    else: 
        user_choose_int = int(user_choose_str)
    
    match user_choose_int:
        case 1:
            print("Dữ liệu gốc:" + raw_input)

        case 2:
            print("\n---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
            print(f"  Họ và tên: {name}")
            print(f"  Tuổi hiện tại: {age} tuổi")
            print("-------------------------------------")
        
        case 3:
            name_parts = name.split(" ")
            email_demo = name_parts[0][0:1] + name_parts[1][0:1] + name_parts[2] + "@company.com"
            email_final = email_demo.lower()

            main_name_upper = name_parts[2].upper()
            member_id = main_name_upper + parts_input[1].strip()[2:]

            print("=" * 45)
            print(f"{"Thẻ thành viên mới":^45}")
            print("=" * 45)
            print(f"  Họ và tên    : {name}")
            print(f"  Mã ID        : {member_id}")
            print(f"  Email        : {email_final}")
            print("=" * 45)
        
        case 4:
            print("Chương trình đã dừng!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue