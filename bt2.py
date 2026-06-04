# code đề bài
""" # Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription) """

""" 
1. Nguyên nhân nằm ở dòng: new_prescription = old_prescription, phép gán với ist của python không tạo ra một bản sao mới,
mà chỉ tạo thêm một biến tham chiếu đến cùng một đối tượng List trong bộ nhớ.
new_prescription.append("Oresol") thực chất là sửa trực tiếp List gốc mà yesterday_prescription cũng đang tham chiếu tới.
2. Có nhiều cách tạo bản sao nông:
Cách 1: Dùng copy()
new_prescription = old_prescription.copy()
Cách 2: Dùng slicing
new_prescription = old_prescription[:]
3. Tại vì string trong py là bất biến ko thể thay đổi mà ở đây đang tồn tại dưới dạng list nên ko thể thay đổi theo cách này
4. Phải gán kết quả trả về vào lại phần tử của danh sách:
    new_prescription[0] = new_prescription[0].replace(
        "Panadol",
        "Paracetamol"
    )
    hoặc
    new_prescription[0] = "Paracetamol"
"""

# code sửa
yesterday_prescription = [
    "Panadol",
    "Vitamin C",
    "Amoxicillin"
]

def update_prescription(old_prescription):

    new_prescription = old_prescription.copy()

    new_prescription[0] = new_prescription[0].replace(
        "Panadol",
        "Paracetamol"
    )

    new_prescription.append("Oresol")

    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)