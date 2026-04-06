file_name = "simple.txt"

#Nó sẽ ghi đè thành như 1 file mới chứ ko phải thêm dữ liệu
try:
    with open(file_name, "w", encoding="utf-8") as f:
        f.write("Dòng đầu tiên. \n")
        f.write("Đây là dòng thứ 2. \n")
        f.write("Và đây là dòng cuối cùng của tệp. \n")
    print(f"Đã tạo/ghi đè file '{file_name}' để kiểm tra")
except Exception as e:
    print(f"Không thể tạo file {file_name}: {e}")


try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read
        print(f"Nội dung của tệp '{file_name}'")
        print(content)
except FileNotFoundError:
    print("Không thể tìm thấy '{file_name}' để đọc")
except Exception as e:
    print(f"Đã gặp lỗi khi đọc file '{file_name}'")


try:
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()
        print(f"Đọc từng dòng '{file_name}'")
        for i, line in enumerate(lines):
            print(f"Dòng {i+1}: {line.strip()}")
except FileNotFoundError:
    print("Không thể tìm thấy '{file_name}' để đọc")