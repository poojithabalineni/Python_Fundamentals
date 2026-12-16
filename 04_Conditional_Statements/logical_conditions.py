# ==========================================
# EXAMPLE 1: Require registration and fee payment
# ==========================================
registered = True
paid = True
if registered and paid:
    print("Enrollment complete")
#
# OUTPUT:
# Enrollment complete

# ==========================================
# EXAMPLE 2: Allow either accepted payment method
# ==========================================
cash = False
card = True
if cash or card:
    print("Payment method accepted")
#
# OUTPUT:
# Payment method accepted

# ==========================================
# EXAMPLE 3: Reject a missing student name
# ==========================================
name = ""
if not name:
    print("Name is required")
#
# OUTPUT:
# Name is required

# ==========================================
# EXAMPLE 4: Check a safe score range
# ==========================================
score = 76
if score >= 50 and score <= 100:
    print("Valid passing score")
#
# OUTPUT:
# Valid passing score

# ==========================================
# EXAMPLE 5: Check a non-empty cart safely
# ==========================================
cart = []
if cart and cart[0] == "milk":
    print("Milk is first")
else:
    print("Cart is empty or starts differently")
#
# OUTPUT:
# Cart is empty or starts differently
