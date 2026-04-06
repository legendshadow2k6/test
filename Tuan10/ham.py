van_ban = "Hello, Python File I/O! This is the first line.\n This is the second line written as part of the same\n And this is the third line.\n And finally the four line in the row"

file_test = "test.txt"

def tao_ghi_de():
    try:
        with open("test.txt","w",encoding="utf-8") as f:
            f.write(van_ban)
            print(f"Đã tạo thành công file '{file_test}.'")
    except Exception as e:
        print(f"Đã gặp lỗi xảy ra khi chạy file '{file_test}'")

def doc_file():
    try:
        with open("test.txt","r",encoding="utf-8") as f:
            lines = f.readlines()
            print(f"Đọc từng dòng trong file '{file_test}'")
            for i, line in enumerate(lines):
                print(f"Dòng {i+1}: '{line.strip()}'")
    except Exception as e:
        print(f"Đã gặp lỗi khi đọc file '{file_test}'")

tao_ghi_de()
doc_file()