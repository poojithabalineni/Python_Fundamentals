# ==========================================
# EXAMPLE 1: Print a small seat grid
# ==========================================
for row in range(1, 3):
    for seat in range(1, 4):
        print(row, seat)
#
# OUTPUT:
# 1 1
# 1 2
# 1 3
# 2 1
# 2 2
# 2 3

# ==========================================
# EXAMPLE 2: Show student and subject pairs
# ==========================================
students = ["Asha", "Dev"]
subjects = ["Math", "Python"]
for student in students:
    for subject in subjects:
        print(student, subject)
#
# OUTPUT:
# Asha Math
# Asha Python
# Dev Math
# Dev Python

# ==========================================
# EXAMPLE 3: Build a compact multiplication table
# ==========================================
for number in range(1, 3):
    for multiplier in range(1, 4):
        print(number * multiplier, end=" ")
    print()
#
# OUTPUT:
# 1 2 3 
# 2 4 6 

# ==========================================
# EXAMPLE 4: Check items across two shop aisles
# ==========================================
aisles = [["tea", "rice"], ["soap", "oil"]]
for aisle in aisles:
    for item in aisle:
        print(item)
#
# OUTPUT:
# tea
# rice
# soap
# oil

# ==========================================
# EXAMPLE 5: Understand inner loop repetition
# ==========================================
for day in ["Mon", "Tue"]:
    for shift in ["AM", "PM"]:
        print(day, shift)
#
# OUTPUT:
# Mon AM
# Mon PM
# Tue AM
# Tue PM
