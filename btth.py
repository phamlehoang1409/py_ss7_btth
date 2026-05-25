raw_input = "nguyen van an; 2004"

parts = raw_input.split(";")
ho_ten = parts[0].strip().title()
nam_sinh = int(parts[1].strip())
tuoi = 2026 - nam_sinh

ho_ten_parts = ho_ten.split()
ho = ho_ten_parts[0]
ten = ho_ten_parts[-1]
ho_dem = "".join([part[0] for part in ho_ten_parts[1:-1]])

email = (ho[0] + ho_dem + ten).lower() + "@company.com"
ma_id = ten.upper() + str(nam_sinh)[-2:]

while True:
    print("\n HỆ THỐNG XỬ LÝ THÀNH VIÊN")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    chon = input("Nhập lựa chọn của bạn : ")

    if chon == '1':
        print(f"Chuỗi dữ liệu gốc hiện tại: {raw_input}")
    elif chon == '2':
        print(f"Họ và tên: {ho_ten}")
        print(f"Tuổi hiện tại: {tuoi}")
    elif chon == '3':
        print(f"Họ và tên: {ho_ten}")
        print(f"Mã ID: {ma_id}")
        print(f"Email: {email}")
        print("-" * 30)
        print(" THẺ THÀNH VIÊN HỌC ")
        print(f" Họ và tên: {ho_ten.ljust(18)} ")
        print(f" Mã ID: {ma_id.ljust(21)} ")
        print(f" Email: {email.ljust(21)} ")
        print("-" * 30)
    elif chon == '4':
        print("Chương trình đã dừng")
        break
    else:
        print("Lựa chọn không hợp lệ")