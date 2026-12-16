# ==========================================
# EXAMPLE 1: Reading a student name
# ==========================================
# INPUT: Ananya
student_name = input()
print("Welcome, " + student_name)
#
# OUTPUT:
# Welcome, Ananya

# ==========================================
# EXAMPLE 2: Converting entered age to an integer
# ==========================================
# INPUT: 19
age = int(input())
print(age + 1)
#
# OUTPUT:
# 20

# ==========================================
# EXAMPLE 3: Reading a shopping price as a decimal
# ==========================================
# INPUT: 24.50
price = float(input())
print(round(price * 2, 2))
#
# OUTPUT:
# 49.0

# ==========================================
# EXAMPLE 4: Reading attendance as text
# ==========================================
# INPUT: present
status = input()
print(status.upper())
#
# OUTPUT:
# PRESENT

# ==========================================
# EXAMPLE 5: Remembering input returns text
# ==========================================
# INPUT: 4
quantity = int(input())
print(quantity * 3)  # Convert numeric input before doing arithmetic.
#
# OUTPUT:
# 12
