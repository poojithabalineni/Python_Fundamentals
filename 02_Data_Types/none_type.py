# ==========================================
# EXAMPLE 1: Representing an unknown coupon
# ==========================================
coupon = None
print(coupon, type(coupon).__name__)
#
# OUTPUT:
# None NoneType

# ==========================================
# EXAMPLE 2: Checking for a missing value
# ==========================================
manager_note = None
print(manager_note is None)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: None is different from the text none
# ==========================================
value = None
print(value == "none")
#
# OUTPUT:
# False

# ==========================================
# EXAMPLE 4: Assigning a value after it becomes available
# ==========================================
room = None
room = "Lab 2"
print(room)
#
# OUTPUT:
# Lab 2

# ==========================================
# EXAMPLE 5: Avoiding arithmetic with None
# ==========================================
balance = None
print(balance is None)  # Check for None before using a value numerically.
#
# OUTPUT:
# True
