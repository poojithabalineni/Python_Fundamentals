# ==========================================
# EXAMPLE 1: Creating a student name
# ==========================================
name = "Ananya"
print(name, type(name).__name__)
#
# OUTPUT:
# Ananya str

# ==========================================
# EXAMPLE 2: Combining registration details
# ==========================================
student = "Maya"
course = "Python"
print(student + " - " + course)
#
# OUTPUT:
# Maya - Python

# ==========================================
# EXAMPLE 3: Using an f-string for a receipt
# ==========================================
item = "Notebook"
price = 45
print(f"{item}: Rs. {price}")
#
# OUTPUT:
# Notebook: Rs. 45

# ==========================================
# EXAMPLE 4: Strings keep their spaces
# ==========================================
message = "  fee paid  "
print(message)
#
# OUTPUT:
#   fee paid  

# ==========================================
# EXAMPLE 5: Using apostrophes inside quotes
# ==========================================
notice = "Student's card is ready"
print(notice)
#
# OUTPUT:
# Student's card is ready
