output_file = "output.txt"

write_into_file = "Hello, Python File I/O! This is the first line.\n" \
"This is the second line written as part of the same"

try:
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(write_into_file)
        print(f"Đã ghi chuỗi vào trong tệp '{output_file}'.")
except IOError as e:
    print(f"Lỗi khi ghi tệp '{output_file}': {e}")

notes_file = "my_notes.txt"
list_of_lines = {
    "Dòng ghi chú số 1. \n"
    "Dòng ghi chú số 2 với một vài thông tin \n"
    "Dòng cuối cùng trong file ghi chú \n"
}

try:
    with open(notes_file,"w", encoding="utf-8") as file:
        file.writelines(list_of_lines)
        print(f"Đã ghi danh sách các dòng vào tệp '{notes_file}'.")
except IOError as e:
    print(f"Lỗi khi ghi tệp '{notes_file}': {e}")
'''
try:
    with open(output_file, "r", encoding="utf-8") as file:
        lines = file.readlines()
        print(f"Đọc từng dòng '{output_file}'")
        for i, line in enumerate(lines):
            print(f"Dòng {i+1}: {line.strip()}")
except FileNotFoundError:
    print("Không thể tìm thấy '{output_file}' để đọc")
'''