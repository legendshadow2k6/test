def tinhtong(n):
    sum = 0
    for i in range(1,n+1):
        sum += n
    print(f"Tong = {sum}")

def ktrnguyento(n):
    if n < 2:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
        return True

def ktrsodaonguoc(n):
    dao = 0
    while(n>0):
        dao = dao * 10 + n % 10
        n //= 10
    return dao


num = int(input("Nhap so nguyen: "))
if ktrsodaonguoc(num) == num:
    print("So nay la so dao nguoc")
else:
    print("Nono")
