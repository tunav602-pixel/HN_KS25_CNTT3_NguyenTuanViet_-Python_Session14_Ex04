student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    """Tính điểm trung bình của 1 sinh viên (Toán, Lý, Hóa)"""
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def find_student_index(records, student_id):
    """Tìm chỉ số (index) của sinh viên trong danh sách dựa trên ID, trả về -1 nếu không thấy"""
    list_id = [s["student_id"] for s in records]
    if student_id in list_id:
        return list_id.index(student_id)
    return -1

# --- Chức năng 1: Xem bảng điểm và học lực ---
def display_grades(records):
    # Bẫy 3: Kiểm tra danh sách rỗng
    if not records:
        print("\n[!] Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    print(f"{'STT':<4} | {'Mã SV':<8} | {'Họ và Tên':<18} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'ĐTB':<5} - Học lực")
    print("-" * 75)
    
    for index, student in enumerate(records):
        avg_score = calculate_average(student)
        
        # Phân loại học lực
        if avg_score >= 8.0:
            rank = "Giỏi"
        elif avg_score >= 6.5:
            rank = "Khá"
        elif avg_score >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu (Cảnh báo đỏ)"
            
        print(f"{index + 1:<4} | [{student['student_id']}] | {student['name']:<18} | {student['math']:<5.1f} | {student['physics']:<5.1f} | {student['chemistry']:<5.1f} | {avg_score:<5.2f} - {rank}")
    print("-" * 75)


# --- Chức năng 2: Cập nhật điểm thi sinh viên ---
def update_student_score(records):
    print("\n--- CẬP NHẬT ĐIỂM THI SINH VIÊN ---")
    
    # Bẫy 1: Nhập và chuẩn hóa mã sinh viên
    id_input = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    index = find_student_index(records, id_input)
    
    if index == -1:
        print(f"[Lỗi] Không tìm thấy sinh viên mang mã {id_input} trong hệ thống!")
        return  # Thoát hàm ngay lập tức
        
    student = records[index]
    print(f"-> Tìm thấy sinh viên: {student['name']}")
    
    # Chọn môn học cần sửa
    while True:
        try:
            subject_choice = int(input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "))
            if subject_choice in [1, 2, 3]:
                break
            print("[Lỗi] Vui lòng chỉ chọn số 1, 2 hoặc 3!")
        except ValueError:
            print("[Lỗi] Vui lòng nhập đúng kiểu dữ liệu số nguyên!")

    # Bản đồ map lựa chọn sang key của dictionary
    subject_map = {1: "math", 2: "physics", 3: "chemistry"}
    subject_name_map = {1: "Toán", 2: "Lý", 3: "Hóa"}
    chosen_key = subject_map[subject_choice]
    chosen_name = subject_name_map[subject_choice]
    
    # Bẫy 2: Nhập và validate điểm số mới
    while True:
        try:
            new_score = float(input(f"Nhập điểm {chosen_name} mới: "))
            if 0 <= new_score <= 10:
                break
            print("[Lỗi] Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("[Lỗi] Điểm số không hợp lệ. Vui lòng nhập lại số!")

    # Cập nhật điểm vào hệ thống
    student[chosen_key] = new_score
    print(f">> Đã cập nhật điểm {chosen_name} của sinh viên '{student['name']}' thành {new_score:.1f}.")


# --- Chức năng 3: Báo cáo thống kê (Đỗ/Trượt) ---
def generate_report(records):
    # Bẫy 3: Kiểm tra danh sách rỗng
    if not records:
        print("\n[!] Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed = 0
    failed = 0
    
    for student in records:
        avg_score = calculate_average(student)
        if avg_score >= 5.0:
            passed += 1
        else:
            failed += 1
            
    # Tính tỷ lệ %
    passed_percentage = (passed / total_students) * 100
    failed_percentage = (failed / total_students) * 100
    
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed_percentage:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed_percentage:.2f}%)")
    print("-" * 22)


# --- Chức năng 4: Tìm sinh viên Thủ khoa ---
def find_valedictorian(records):
    # Bẫy 3: Kiểm tra danh sách rỗng
    if not records:
        print("\n[!] Hệ thống chưa có dữ liệu sinh viên.")
        return

    # Thuật toán tìm Max
    valedictorian = records[0]
    max_avg = calculate_average(records[0])
    
    for student in records[1:]:
        current_avg = calculate_average(student)
        if current_avg > max_avg:
            max_avg = current_avg
            valedictorian = student
            
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("-" * 26)


while True:
    try:
        choice = int(input('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
Chọn chức năng (1-5): '''))
            
        if choice <= 0 or choice > 5:
            print("[Lỗi] Menu không tồn tại! Vui lòng chọn từ 1 đến 5.")
            continue

        match choice:
            case 1:
                display_grades(student_records)
            case 2:
                update_student_score(student_records)
            case 3:
                generate_report(student_records)
            case 4:
                find_valedictorian(student_records)
            case 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break

    except ValueError:
        print("[Lỗi] Vui lòng nhập đúng kiểu dữ liệu chữ số!")
