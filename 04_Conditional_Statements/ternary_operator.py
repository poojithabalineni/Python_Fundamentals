# ==========================================
# EXAMPLE 1: Choose a pass status
# ==========================================
score = 68
status = "Pass" if score >= 50 else "Try again"
print(status)
#
# OUTPUT:
# Pass

# ==========================================
# EXAMPLE 2: Choose an attendance label
# ==========================================
present = True
label = "Present" if present else "Absent"
print(label)
#
# OUTPUT:
# Present

# ==========================================
# EXAMPLE 3: Select a delivery fee
# ==========================================
subtotal = 1200
fee = 0 if subtotal >= 1000 else 75
print(fee)
#
# OUTPUT:
# 0

# ==========================================
# EXAMPLE 4: Choose a greeting from registration status
# ==========================================
registered = False
message = "Welcome back" if registered else "Please register"
print(message)
#
# OUTPUT:
# Please register

# ==========================================
# EXAMPLE 5: Use a regular if for complex decisions
# ==========================================
balance = 50
message = "Enough" if balance >= 100 else "Add funds"
print(message)  # Keep a conditional expression short and readable.
#
# OUTPUT:
# Add funds
