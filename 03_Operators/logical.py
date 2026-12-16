# ==========================================
# EXAMPLE 1: Require registration and payment
# ==========================================
registered = True
paid = True
print(registered and paid)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 2: Allow cash or card payment
# ==========================================
cash_available = False
card_available = True
print(cash_available or card_available)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: Negate an absence flag
# ==========================================
absent = False
print(not absent)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Combine an age and registration check
# ==========================================
age = 19
registered = True
print(age >= 18 and registered)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 5: Short-circuit a safe list check
# ==========================================
cart = []
print(bool(cart) and cart[0] == "milk")
#
# OUTPUT:
# False
