def tinh_cuoc_taxi(km):
    tien = 0
    if km < 2:
        tien = km * 15000
    elif km > 2 and km < 30:
        tien = km * 12000
    elif km > 31:
        tien = km * 10000
    if km > 50:
        tien = tien * 0.5
    return tien

so_km = int(input("Nhap so km khach da di: "))
print(f"Tong so tien phai tra: {tinh_cuoc_taxi(so_km)}")