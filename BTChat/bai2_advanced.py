def create_bill(product_name, quanlity, price , discount = 0):
    thanhtien = quanlity * price * (1-discount/100)
    return thanhtien

product_name = input("Nhap ten san pham: ")
quanlity = int(input("Nhap so luong: "))
price = int(input("Nhap don gia: "))
discount = int(input("Nhap pham tram giam gia: "))
print(f"Hoa don mua{quanlity} {product_name}: \n Tong tien = {create_bill(product_name, quanlity, price, discount)}")
