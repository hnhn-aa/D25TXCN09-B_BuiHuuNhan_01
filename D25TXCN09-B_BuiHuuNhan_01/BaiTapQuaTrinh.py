DANH_SACH_SV = []


def tinh_diem_tb(diem_toan, diem_ly, diem_hoa):
    return round((diem_toan + diem_ly + diem_hoa) / 3, 2)


def xep_loai_hoc_luc(diem_tb):
    if diem_tb < 5.0:
        return "Yếu"
    elif diem_tb < 7.0:
        return "TB"
    elif diem_tb < 8.0:
        return "Khá"
    else:
        return "Giỏi"


def nhap_diem_hop_le(mon_hoc):
    while True:
        try:
            diem = float(input(f"Nhập điểm {mon_hoc}: "))
            if 0 <= diem <= 10:
                return diem
            print("[Lỗi] Điểm phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("[Lỗi] Vui lòng nhập một số hợp lệ.")


def chuc_nang_1_hien_thi():
    if not DANH_SACH_SV:
        print("\n[Thông báo] Danh sách sinh viên đang trống.")
        return
    print("\n" + "=" * 85)
    print(
        f"{'Mã SV':<10} | {'Họ và Tên':<25} | {'Toán':<6} | {'Lý':<6} | {'Hóa':<6} | {'ĐTB':<6} | {'Xếp Loại':<10}"
    )
    print("-" * 85)
    for sv in DANH_SACH_SV:
        print(
            f"{sv['id']:<10} | {sv['ten']:<25} | {sv['diem_toan']:<6} | {sv['diem_ly']:<6} | {sv['diem_hoa']:<6} | {sv['diem_tb']:<6} | {sv['xep_loai']:<10}"
        )
    print("=" * 85)


def chuc_nang_2_them_moi():
    print("\n--- THÊM MỚI SINH VIÊN ---")
    while True:
        ma_sv = input("Nhập Mã SV: ").strip()
        if not ma_sv:
            print("[Lỗi] Mã SV không được để trống.")
            continue
        trung_ma = False
        for sv in DANH_SACH_SV:
            if sv["id"].lower() == ma_sv.lower():
                trung_ma = True
                break
        if trung_ma:
            print("[Lỗi] Mã SV đã tồn tại. Vui lòng nhập mã khác!")
        else:
            break

    ten = input("Nhập Họ và Tên: ").strip()
    diem_toan = nhap_diem_hop_le("Toán")
    diem_ly = nhap_diem_hop_le("Lý")
    diem_hoa = nhap_diem_hop_le("Hóa")

    dtb = tinh_diem_tb(diem_toan, diem_ly, diem_hoa)
    xl = xep_loai_hoc_luc(dtb)

    sinh_vien_moi = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": diem_toan,
        "diem_ly": diem_ly,
        "diem_hoa": diem_hoa,
        "diem_tb": dtb,
        "xep_loai": xl,
    }
    DANH_SACH_SV.append(sinh_vien_moi)
    print(f"\n[Thành công] Đã thêm sinh viên {ten} vào danh sách.")


def chuc_nang_3_cap_nhat():
    print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
    ma_sv = input("Nhập Mã SV cần sửa: ").strip()
    for sv in DANH_SACH_SV:
        if sv["id"].lower() == ma_sv.lower():
            print(f"Tìm thấy sinh viên: {sv['ten']}")
            sv["diem_toan"] = nhap_diem_hop_le("Toán mới")
            sv["diem_ly"] = nhap_diem_hop_le("Lý mới")
            sv["diem_hoa"] = nhap_diem_hop_le("Hóa mới")
            sv["diem_tb"] = tinh_diem_tb(
                sv["diem_toan"], sv["diem_ly"], sv["diem_hoa"]
            )
            sv["xep_loai"] = xep_loai_hoc_luc(sv["diem_tb"])
            print("[Thành công] Cập nhật thông tin điểm số hoàn tất.")
            return
    print("[Thông báo] Không tìm thấy sinh viên có mã vừa nhập.")


def chuc_nang_4_xoa():
    print("\n--- XÓA SINH VIÊN ---")
    ma_sv = input("Nhập Mã SV cần xóa: ").strip()
    for sv in DANH_SACH_SV:
        if sv["id"].lower() == ma_sv.lower():
            confirm = (
                input(
                    f"Bạn có chắc muốn xóa sinh viên {sv['ten']}? (y/n): "
                )
                .strip()
                .lower()
            )
            if confirm == "y":
                DANH_SACH_SV.remove(sv)
                print("[Thành công] Đã xóa sinh viên khỏi danh sách.")
            else:
                print("[Hủy] Đã hủy thao tác xóa.")
            return
    print("[Thông báo] Không tìm thấy sinh viên có mã vừa nhập.")


def chuc_nang_5_tim_kiem():
    print("\n--- TÌM KIẾM SINH VIÊN ---")
    tu_khoa = input("Nhập Tên hoặc Mã SV cần tìm: ").strip().lower()
    ket_qua = []
    for sv in DANH_SACH_SV:
        if tu_khoa in sv["id"].lower() or tu_khoa in sv["ten"].lower():
            ket_qua.append(sv)

    if ket_qua:
        print(f"\n[Kết quả] Tìm thấy {len(ket_qua)} sinh viên phù hợp:")
        print("\n" + "=" * 85)
        print(
            f"{'Mã SV':<10} | {'Họ và Tên':<25} | {'Toán':<6} | {'Lý':<6} | {'Hóa':<6} | {'ĐTB':<6} | {'Xếp Loại':<10}"
        )
        print("-" * 85)
        for sv in ket_qua:
            print(
                f"{sv['id']:<10} | {sv['ten']:<25} | {sv['diem_toan']:<6} | {sv['diem_ly']:<6} | {sv['diem_hoa']:<6} | {sv['diem_tb']:<6} | {sv['xep_loai']:<10}"
            )
        print("=" * 85)
    else:
        print("[Thông báo] Không tìm thấy kết quả nào phù hợp.")


def chuc_nang_6_sap_xep():
    print("\n--- SẮP XẾP DANH SÁCH SINH VIÊN ---")
    print("1. Sắp xếp theo Điểm TB giảm dần")
    print("2. Sắp xếp theo Tên tăng dần (A-Z)")
    luachon = input("Mời bạn chọn kiểu sắp xếp (1 hoặc 2): ").strip()
    if luachon == "1":
        DANH_SACH_SV.sort(key=lambda x: x["diem_tb"], reverse=True)
        print("[Thành công] Đã sắp xếp danh sách theo Điểm TB giảm dần.")
        chuc_nang_1_hien_thi()
    elif luachon == "2":
        DANH_SACH_SV.sort(key=lambda x: x["ten"].lower())
        print("[Thành công] Đã sắp xếp danh sách theo Tên tăng dần (A-Z).")
        chuc_nang_1_hien_thi()
    else:
        print("[Lỗi] Lựa chọn không hợp lệ.")


def chuc_nang_7_thong_ke():
    print("\n--- THỐNG KÊ ĐIỂM TB ---")
    gioi, kha, tb, yeu = 0, 0, 0, 0
    for sv in DANH_SACH_SV:
        if sv["xep_loai"] == "Giỏi":
            gioi += 1
        elif sv["xep_loai"] == "Khá":
            kha += 1
        elif sv["xep_loai"] == "TB":
            tb += 1
        elif sv["xep_loai"] == "Yếu":
            yeu += 1
    print(f"Tổng số sinh viên hiện tại: {len(DANH_SACH_SV)}")
    print(f"  - Học lực Giỏi: {gioi} sinh viên")
    print(f"  - Học lực Khá: {kha} sinh viên")
    print(f"  - Học lực TB: {tb} sinh viên")
    print(f"  - Học lực Yếu: {yeu} sinh viên")


def chuc_nang_8_max_min():
    print("\n--- LIỆT KÊ SV ĐIỂM TB CAO NHẤT / THẤP NHẤT ---")
    if not DANH_SACH_SV:
        print("[Thông báo] Danh sách trống.")
        return
    max_diem = DANH_SACH_SV[0]["diem_tb"]
    min_diem = DANH_SACH_SV[0]["diem_tb"]
    for sv in DANH_SACH_SV:
        if sv["diem_tb"] > max_diem:
            max_diem = sv["diem_tb"]
        if sv["diem_tb"] < min_diem:
            min_diem = sv["diem_tb"]

    print(f"\n[*] Điểm TB cao nhất là: {max_diem}")
    for sv in DANH_SACH_SV:
        if sv["diem_tb"] == max_diem:
            print(f"  - {sv['id']} | {sv['ten']} | Điểm TB: {sv['diem_tb']}")
    print(f"\n[*] Điểm TB thấp nhất là: {min_diem}")
    for sv in DANH_SACH_SV:
        if sv["diem_tb"] == min_diem:
            print(f"  - {sv['id']} | {sv['ten']} | Điểm TB: {sv['diem_tb']}")


def chuc_nang_9_phan_loai():
    print("\n--- PHÂN LOẠI HỌC LỰC SINH VIÊN ---")
    chuc_nang_1_hien_thi()


def main():
    while True:
        print("\n" + "=" * 20 + " MENU CHỨC NĂNG " + "=" * 20)
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê điểm TB")
        print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
        print("9. Phân loại học lực sinh viên")
        print("10. Thoát")
        print("=" * 56)

        choice = input("Mời nhập lựa chọn của bạn (1-10): ").strip()

        match choice:
            case "1":
                chuc_nang_1_hien_thi()
            case "2":
                chuc_nang_2_them_moi()
            case "3":
                chuc_nang_3_cap_nhat()
            case "4":
                chuc_nang_4_xoa()
            case "5":
                chuc_nang_5_tim_kiem()
            case "6":
                chuc_nang_6_sap_xep()
            case "7":
                chuc_nang_7_thong_ke()
            case "8":
                chuc_nang_8_max_min()
            case "9":
                chuc_nang_9_phan_loai()
            case "10":
                print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
                break
            case _:
                print(
                    "[Lỗi] Lựa chọn không đúng. Vui lòng nhập số từ 1 đến 10."
                )


if __name__ == "__main__":
    main()