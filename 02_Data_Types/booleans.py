# ==========================================
# EXAMPLE 1: Recording attendance status
# ==========================================
present = True
print(present, type(present).__name__)
#
# OUTPUT:
# True bool

# ==========================================
# EXAMPLE 2: Comparing a payment with the bill
# ==========================================
paid = 500 == 500
print(paid)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: Checking whether a student is late
# ==========================================
arrival_minute = 9
print(arrival_minute > 8)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Negating a boolean value
# ==========================================
registered = False
print(not registered)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 5: Boolean results from membership
# ==========================================
print("tea" in ["tea", "coffee"])
#
# OUTPUT:
# True
