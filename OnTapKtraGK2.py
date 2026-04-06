products = { 
"SP01": {"name": "Chuột Logitech", "price": 500, "category": "Phụ kiện", "stock": 20}, 
"SP02": {"name": "Bàn phím cơ", "price": 1200, "category": "Phụ kiện", "stock": 5}, 
"SP03": {"name": "Màn hình Dell", "price": 4500, "category": "Máy tính", "stock": 10}, 
"SP04": {"name": "Cáp HDMI", "price": 100, "category": "Phụ kiện", 
"stock": 50} 
}
VOUCHERS = ( 
("WELCOME", 0.10, 100), # Giảm 10%, tối đa 100k 
("MEGA", 0.20, 500)     
) 
flash_sale_items = {"SP01", "SP02", "SP04"}
cart = [ 
{"item_id": "SP01", "qty": 2}, 
{"item_id": "SP03", "qty": 1}, 
{"item_id": "SP05", "qty": 1} # Tạm thời chưa có trong danh mục 
]

for code, discount, max_discount in VOUCHERS:
    if code == "MEGA":
        print(f"Ma {code} giam {int(discount*100)}%, toi da {max_discount}K")

products["SP05"] = {
    "name": "Tai nghe Sony",
    "price": 2000,
    "category": "Âm thanh",
    "stock": 10
}

for items in cart:
    if items["item_id"] in flash_sale_items:
        print(f"San pham trong gio duoc ap dung Flash Sale: {items['item_id']}")

subtotal = 0

for item in cart:
    item_id = item["item_id"]
    qty = item["qty"]
    

    if item_id in products:   # kiểm tra sản phẩm có tồn tại
        stock = products[item_id]["stock"]
        price = products[item_id]["price"]
        

        if qty <= stock:      # kiểm tra tồn kho
            subtotal += price * qty
            products[item_id]["stock"] -= qty
            print(f"Da them {products[item_id]["name"]} x{qty} vao hoa don")
        else:
            print(f"San pham {item_id} khong du hang")
    else:
        print(f"San pham {item_id} khong ton tai")

print("Tong tien tam tinh:", subtotal)

