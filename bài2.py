# new_prescription.append("Oresol") lại làm thay đổi cả yesterday_prescription trong Python, khi viết new_prescription = old_prescription, ta không tạo ra một bản sao mới mà chỉ tạo thêm một “nhãn” trỏ đến cùng vùng nhớ mọi thay đổi trên new_prescription cũng đồng thời táv động lên old_prescription

# Cách tạo bản sao độc lập của List có nhiều cách như là
#dùng cú pháp cắt lát: new_prescription = old_prescription
# Dùng hàm list() new_prescription = list(old_prescription)
# Dùng copy module: import copy new_prescription = copy.copy(old_prescription) hoặc copy.deepcopy nếu nó là lồng nhau

# new_prescription[0].replace"Panadol" "Paracetamol" không có tác dụng vì replace() trả về một chuỗi mới nhưng mà lập trình viên không gán lại chuỗi đó vào vị trí index 0. Do String là immutable phần tử gốc trong list vẫn iữ nguyên
# cú pgaps này dunbg để cập nhật phần tử new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription[:]
    
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    new_prescription.append("Oresol")
    
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)
