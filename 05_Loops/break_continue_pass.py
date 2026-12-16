# ==========================================
# EXAMPLE 1: Stop searching after a student is found
# ==========================================
students = ["Asha", "Maya", "Ravi"]
for student in students:
    if student == "Maya":
        print("Found", student)
        break
#
# OUTPUT:
# Found Maya

# ==========================================
# EXAMPLE 2: Skip an absent employee
# ==========================================
attendance = ["present", "absent", "present"]
for status in attendance:
    if status == "absent":
        continue
    print(status)
#
# OUTPUT:
# present
# present

# ==========================================
# EXAMPLE 3: Use pass as a temporary no-op
# ==========================================
for item in ["bread", "milk"]:
    if item == "milk":
        pass  # pass keeps the block syntactically valid and does nothing.
    print(item)
#
# OUTPUT:
# bread
# milk

# ==========================================
# EXAMPLE 4: Break at a budget limit
# ==========================================
prices = [20, 30, 200, 15]
for price in prices:
    if price > 100:
        print("Over limit")
        break
    print(price)
#
# OUTPUT:
# 20
# 30
# Over limit

# ==========================================
# EXAMPLE 5: Continue past zero attendance
# ==========================================
days = [1, 0, 1]
for present in days:
    if present == 0:
        continue
    print("Present")
#
# OUTPUT:
# Present
# Present
