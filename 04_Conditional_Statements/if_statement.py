# ==========================================
# EXAMPLE 1: Show a message for a paid fee
# ==========================================
fee_paid = True
if fee_paid:
    print("Payment received")
#
# OUTPUT:
# Payment received

# ==========================================
# EXAMPLE 2: Check for full attendance
# ==========================================
days_present = 20
if days_present == 20:
    print("Perfect attendance")
#
# OUTPUT:
# Perfect attendance

# ==========================================
# EXAMPLE 3: Apply a shopping discount threshold
# ==========================================
subtotal = 1200
if subtotal >= 1000:
    print("Discount available")
#
# OUTPUT:
# Discount available

# ==========================================
# EXAMPLE 4: Check a positive bank balance
# ==========================================
balance = 250
if balance > 0:
    print("Account has funds")
#
# OUTPUT:
# Account has funds

# ==========================================
# EXAMPLE 5: A false condition skips its block
# ==========================================
registered = False
if registered:
    print("Already registered")
print("Check complete")
#
# OUTPUT:
# Check complete
