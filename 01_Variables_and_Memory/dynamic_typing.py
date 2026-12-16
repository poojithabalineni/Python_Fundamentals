# ==========================================
# EXAMPLE 1: Integer value and type
# ==========================================
value = 25
print(value, type(value).__name__)
#
# OUTPUT:
# 25 int

# ==========================================
# EXAMPLE 2: Rebinding a name to text
# ==========================================
value = 25
value = "twenty-five"
print(value, type(value).__name__)
#
# OUTPUT:
# twenty-five str

# ==========================================
# EXAMPLE 3: Rebinding a shopping total
# ==========================================
total = 99.50
total = "paid"
print(total)
#
# OUTPUT:
# paid

# ==========================================
# EXAMPLE 4: Checking the current value
# ==========================================
attendance = True
print(type(attendance).__name__)
#
# OUTPUT:
# bool

# ==========================================
# EXAMPLE 5: A name refers to its current object
# ==========================================
balance = 1000
balance = balance + 250
print(balance)  # The integer object is replaced by a new result.
#
# OUTPUT:
# 1250
