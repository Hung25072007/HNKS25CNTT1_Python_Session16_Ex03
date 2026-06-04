""" 
    Phân tích Input/Output các hàm
    validate_gender(gender_input)
    Input: Chuỗi giới tính.
    Output: True nếu là "Nam" hoặc "Nu", ngược lại trả về False.
    find_patient_index(patient_list, patient_id)
    Input: Danh sách bệnh nhân và mã bệnh nhân.
    Output: Trả về vị trí (index) của bệnh nhân nếu tìm thấy, không tìm thấy trả về -1.
    display_patients(patient_list)
    Input: Danh sách bệnh nhân.
    Output: Hiển thị thông tin bệnh nhân ra màn hình.
    add_patient(patient_list)
    Input: Danh sách bệnh nhân.
    Output: Thêm bệnh nhân mới vào danh sách sau khi kiểm tra hợp lệ.
    update_diagnosis(patient_list)
    Input: Danh sách bệnh nhân.
    Output: Cập nhật chẩn đoán bệnh cho bệnh nhân theo mã.
    search_by_disease(patient_list)
    Input: Danh sách bệnh nhân và từ khóa bệnh.
    Output: Hiển thị các bệnh nhân phù hợp và thống kê số lượng.
 """

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender = gender_input.strip().lower()

    if gender == "nam" or gender == "nu":
        return True

    return False

def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for index in range(len(patient_list)):
        if patient_list[index][0] == patient_id:
            return index

    return -1

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for i in range(len(patient_list)):
        patient = patient_list[i]

        print(
            f"{i+1}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )

def add_patient(patient_list):

    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ").strip()

        if validate_gender(gender):
            gender = gender.strip().capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    new_patient = [
        patient_id,
        patient_name,
        gender,
        disease
    ]

    patient_list.append(new_patient)

    print("\nTiếp nhận bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào danh sách là:")
    print(new_patient)

def update_diagnosis(patient_list):

    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_disease = input(
        "Nhập chẩn đoán mới: "
    ).strip().capitalize()

    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_disease

    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):

    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input(
        "Nhập từ khóa tên bệnh: "
    ).strip()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:

        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(
        f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'."
    )

def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")

        choice = input(
            "Nhập lựa chọn của bạn: "
        ).strip()

        if choice == "1":
            display_patients(patients)

        elif choice == "2":
            add_patient(patients)

        elif choice == "3":
            update_diagnosis(patients)

        elif choice == "4":
            search_by_disease(patients)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
            )

main()