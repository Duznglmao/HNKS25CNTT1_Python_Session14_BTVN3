"""
Input: Lựa chọn menu, thông tin học viên 
Output: Danh sách học viên, kết quả xếp loại học lực hoặc các thông báo lỗi

Giải pháp:
Sử dụng vòng lặp while với match-case để điều hướng menu
Tách biệt các logic nghiệp vụ thành các hàm chức năng độc lập 
Sử dụng hàm phụ trợ validate_score() kiểm tra tính hợp lệ của điểm số (từ 0 đến 10, bắt lỗi ép kiểu float)
Sử dụng hàm phụ trợ find_student_by_id() để tìm học viên theo ID, trả về index hoặc -1
Sử dụng hàm phụ trợ get_rank() nhận điểm trung bình và trả về chuỗi xếp loại

Luồng chương trình:
Bước 1: Hiển thị menu, nhận lựa chọn từ người dùng và điều hướng bằng match-case đến các hàm xử lý
Bước 2: Các hàm thực thi nhiệm vụ tương ứng:
Case 1: Gọi display_students() để duyệt và in danh sách học viên
Case 2: Gọi add_student() để nhập, validate dữ liệu rồi append vào list
Case 3: Gọi update_score() để tìm học viên và cập nhật điểm mới
Case 4: Gọi evaluate_students() để tính điểm trung bình và xếp loại
Case 5: Thoát chương trình bằng lệnh break
"""

LINE = "=" * 45

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    """Kiểm tra điểm số có phải là số thực từ 0 đến 10 hay không."""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    """Tìm kiếm học viên theo ID và trả về vị trí index trong danh sách (hoặc -1 nếu không thấy)."""
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1

def get_rank(average_score):
    """Nhận điểm trung bình và trả về chuỗi xếp loại tương ứng."""
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    """Hiển thị toàn bộ danh sách học viên hiện tại."""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    
    print("Danh sách học viên:")
    for index, std in enumerate(student_list, start=1):
        print(f"{index}. Mã: {std['student_id']} | Tên: {std['name']} | Toán: {std['math_score']} | Anh: {std['english_score']}")

def add_student(student_list):
    """Nhập thông tin, validate dữ liệu và thêm mới học viên vào danh sách."""
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue
        
        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    while True:
        name = input("Nhập tên học viên: ").strip()
        if not name:
            print("Tên học viên không được để trống, vui lòng nhập lại.")
            continue
        name = name.title()
        break

    while True:
        math_input = input("Nhập điểm Toán: ").strip()
        if not validate_score(math_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        math_score = float(math_input)
        break

    while True:
        english_input = input("Nhập điểm Anh: ").strip()
        if not validate_score(english_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        english_score = float(english_input)
        break

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    """Cập nhật điểm số cho học viên dựa trên mã học viên được tìm thấy."""
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)
    
    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    student = student_list[index]
    print(f"Đang cập nhật điểm cho học viên: {student['name']}")

    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        if not validate_score(math_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        student["math_score"] = float(math_input)
        break

    while True:
        english_input = input("Nhập điểm Anh mới: ").strip()
        if not validate_score(english_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        student["english_score"] = float(english_input)
        break

    print("Cập nhật điểm thành công!")

def evaluate_students(student_list):
    """Tính điểm trung bình và hiển thị kết quả xếp loại học lực của toàn bộ học viên."""
    if not student_list:
        print("Danh sách học viên hiện đang trống, không thể đánh giá.")
        return
    
    print("Kết quả đánh giá học lực:")
    for std in student_list:
        avg_score = (std["math_score"] + std["english_score"]) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {std['student_id']} | Tên: {std['name']} | ĐTB: {avg_score:.2f} | Xếp loại: {rank}")


while True:
    print(f"""
{LINE}
    HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY
{LINE}
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
{LINE}
""")
    
    user_choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    if not user_choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    user_choice = int(user_choice_input)
    if user_choice not in [1, 2, 3, 4, 5]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match user_choice:
        case 1:
            display_students(students)
        case 2:
            add_student(students)
        case 3:
            update_score(students)
        case 4:
            evaluate_students(students)
        case 5:
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break