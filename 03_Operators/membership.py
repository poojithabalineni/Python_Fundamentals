# ==========================================
# EXAMPLE 1: Check a student in attendance
# ==========================================
attendance = ["Maya", "Ravi"]
print("Maya" in attendance)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 2: Check an item missing from a cart
# ==========================================
cart = ["soap", "rice"]
print("tea" not in cart)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: Find a letter in a course name
# ==========================================
course = "Python Basics"
print("P" in course)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Check a key in a fee record
# ==========================================
fee_record = {"name": "Asha", "paid": True}
print("paid" in fee_record)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 5: Dictionary membership checks keys
# ==========================================
record = {"salary": 50000}
print("50000" in record)  # Values are not checked unless you use .values().
#
# OUTPUT:
# False
