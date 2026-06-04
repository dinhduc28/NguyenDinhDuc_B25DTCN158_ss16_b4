import datetime
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()
    for i, record in enumerate(records):
        if record.startswith(patient_id):
            return i
    return -1
def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
        for i, record in enumerate(records, start=1):
            fields = record.split("-")
            print(f"{i}. [{fields[0]}] {fields[1]:15} | Năm sinh: {fields[2]} | Chẩn đoán: {fields[3]}")
        print("--------------------------------------------------------------------------")

def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ").title()
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    year = input("Nhập năm sinh: ").strip()
    current_year = datetime.datetime.now().year
    if not year.isdigit() or not (1900 <= int(year) <= current_year):
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return

    diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ").capitalize()
    if not diagnosis:
        print("Chẩn đoán không được để trống!")
        return

    record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(record)
    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(records, patient_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    fields = records[index].split("-")
    print(f"Tìm thấy bệnh nhân: {fields[1]}")
    print(f"Chẩn đoán hiện tại: {fields[3]}")
    new_diag = input("Nhập chẩn đoán mới: ").strip().replace("-", " ").capitalize()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return

    fields[3] = new_diag
    records[index] = "-".join(fields)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.datetime.now().year
    tre_em = truong_thanh = cao_tuoi = 0

    for record in records:
        fields = record.split("-")
        year = int(fields[2])
        age = current_year - year
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ")
        if not choice.isdigit() or int(choice) not in range(1, 6):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        choice = int(choice)
        if choice == 1:
            display_records(patient_records)
        elif choice == 2:
            add_patient(patient_records)
        elif choice == 3:
            update_diagnosis(patient_records)
        elif choice == 4:
            generate_age_report(patient_records)
        elif choice == 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

if __name__ == "__main__":
    main()