library_inventory = { 
"B001": {"title": "Lập trình Python", "author": "Guido", "category": "Kỹ thuật", "quantity": 5}, 
"B002": {"title": "Đắc Nhân Tâm", "author": "Dale C.", "category": "Kỹ năng", "quantity": 10}, 
"B003": {"title": "Clean Code", "author": "Robert M.", "category": "Kỹ thuật", "quantity": 3} 
} 
# Quy định thư viện: (Số ngày mượn tối đa, Phí phạt mỗi ngày trễ) (Tuple) 
LIBRARY_RULES = (14, 5000) 
# Lịch sử mượn sách (List trống) 
borrowing_history = [] 

print(f"So ngay muon sach toi da: {LIBRARY_RULES[0]} ngay")
library_inventory["B004"] = {
    'title': 'Nhà Giả Kim',
    'author': 'Paulo C.',
    'category': 'Tiểu thuyết',
    'quantity': 7
}
print(library_inventory)

#category = {book["category"] for book in library_inventory.values()}
category = set()
for book in library_inventory.values():
    category.add(book["category"])
print(f"Cac the loai: {category}")

tittle = []
for book in library_inventory.values():
    if book["category"] == "Kỹ thuật":
        tittle.append(book["title"])

print(f"Các sách kỹ thuật: {tittle}")

borrows = [
    ("S01","B001",20),
    ("S02","B001",10),
    ("S01","B003", 16),
    ("S03","B999",5)
]

for student_id, book_id, days_kept in borrows:
    if book_id in library_inventory and library_inventory[book_id]["quantity"] > 0:
        library_inventory[book_id]["quantity"] -= 1

        borrowing_history.append({
            "student_id": student_id,
            "book_id": book_id,
            "days_kept": days_kept
        })

    else:
        print("Loi: Ma sach", book_id,"khong ton tai hoac da het")

print(f"So luong con lai cua B001: {library_inventory["B001"]["quantity"]}")
print(f"Lich su muon: {borrowing_history}")

penalty_report = {}
max_days = LIBRARY_RULES[0]
fine_per_day = LIBRARY_RULES[1]

for record in borrowing_history:
    student = record["student_id"]
    days = record["days_kept"]

    if days > max_days:
        late_days = days - max_days
        fine = late_days * fine_per_day

        if student in penalty_report:
            penalty_report[student] += fine
        else:
            penalty_report[student] = fine

print(penalty_report)
        