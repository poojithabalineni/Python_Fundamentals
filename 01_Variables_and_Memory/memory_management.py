# ==========================================
# EXAMPLE 1: A name keeps an object reachable
# ==========================================
cart = ["soap", "rice"]
print(cart)
#
# OUTPUT:
# ['soap', 'rice']

# ==========================================
# EXAMPLE 2: Deleting a name removes that reference
# ==========================================
temporary = "registration draft"
del temporary
print("Temporary name removed")  # The object is reclaimed when no references remain.
#
# OUTPUT:
# Temporary name removed

# ==========================================
# EXAMPLE 3: Two references keep a list reachable
# ==========================================
items = ["notebook"]
alias = items
del items
print(alias)
#
# OUTPUT:
# ['notebook']

# ==========================================
# EXAMPLE 4: Rebinding releases the old reference
# ==========================================
message = "pending"
message = "confirmed"
print(message)
#
# OUTPUT:
# confirmed

# ==========================================
# EXAMPLE 5: Python manages object memory automatically
# ==========================================
balance = 750
print(balance)  # Avoid manual memory management for ordinary Python objects.
#
# OUTPUT:
# 750
