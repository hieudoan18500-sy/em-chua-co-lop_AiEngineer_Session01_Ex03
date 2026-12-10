# print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
# name_patient = input("Nhập tên bệnh nhân : ")
# weight = input("Nhập cân nặng bệnh nhân : ")

# print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
# print("Bệnh nhân : " , name_patient)
# print("Cân nặng đã nhập : " , weight)

# # Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
# print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : " , type(weight))

# luồng thực thi của bản gốc là: gõ bệnh nhân và cân nặng đều trả về dạng string => tên bệnh nhân thì đúng kiểu dữ liệu, nhưng cân nặng thì bị sai, đặc điểm của hàm input() là mọi dữ liệu bên trong đó đều về dạng string => nhập dữ liệu là số thì sẽ bị về lại dạng chuỗi, sửa như sau: 

print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : " , name_patient)
print("Cân nặng đã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : " , type(weight))
