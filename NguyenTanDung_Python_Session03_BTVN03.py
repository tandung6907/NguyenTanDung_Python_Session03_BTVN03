# Input (mỗi nhân viên):
#   - employee_code : chuỗi (VD: NV001, DEV099)
#   - full_name     : chuỗi (họ và tên đầy đủ)
#   - department    : chuỗi (VD: IT, Marketing, Kế toán)
#
# Output:
#   - Hợp lệ  -> in Phiếu Hồ Sơ Điện Tử ra màn hình
#   - Không hợp lệ -> in cảnh báo, KHÔNG in phiếu
#
# Edge cases cần xử lý:
#   - Bẫy 1: chuỗi rỗng (người dùng bấm Enter ngay)
#   - Bẫy 2: chuỗi chỉ có khoảng trắng ("   ")
#   Cả hai trường hợp đều bị chặn bằng .strip() == ""
#
# Thuật toán (Pseudocode):
#   Lặp 3 lần:
#       Nhập employee_code, full_name, department
#       Nếu employee_code hoặc full_name không hợp lệ:
#           In cảnh báo -> bỏ qua, sang người tiếp theo
#       Ngược lại:
#           In Phiếu Hồ Sơ Điện Tử
#   In thông báo hoàn thành

TOTAL_EMPLOYEES = 3

print("=" * 50)
print("  HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ - TECHCORP")
print("=" * 50)

for i in range(1, TOTAL_EMPLOYEES + 1):
    print(f"\n>>> Nhân viên {i}/{TOTAL_EMPLOYEES}")

    employee_code = input("  Mã nhân viên : ").strip()
    full_name     = input("  Họ và tên    : ").strip()
    department    = input("  Phòng ban    : ").strip()

    # Kiểm tra edge case: mã hoặc tên rỗng / chỉ khoảng trắng
    if not employee_code or not full_name:
        print("\n  [CẢNH BÁO] DỮ LIỆU TÊN HOẶC MÃ KHÔNG HỢP LỆ!")
        print("  Hãy bổ sung hồ sơ cho nhân viên này.")
        continue  # Bỏ qua in phiếu, sang nhân viên tiếp theo

    # Dữ liệu hợp lệ -> in Phiếu Hồ Sơ Điện Tử
    print("\n  " + "-" * 40)
    print("        PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("  " + "-" * 40)
    print(f"  Mã nhân viên : {employee_code}")
    print(f"  Họ và tên    : {full_name}")
    print(f"  Phòng ban    : {department if department else '(Chưa cung cấp)'}")
    print("  " + "-" * 40)

print("\n" + "=" * 50)
print("  Đã hoàn tất onboarding cho 3 nhân viên hôm nay!")
print("=" * 50)