# ==========================================
# EXAMPLE 1: Compare equal but separate lists
# ==========================================
first = [1, 2]
second = [1, 2]
print(first == second, first is second)
#
# OUTPUT:
# True False

# ==========================================
# EXAMPLE 2: Compare an alias to its original
# ==========================================
basket = ["apples"]
alias = basket
print(basket is alias)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: Check a missing coupon with is
# ==========================================
coupon = None
print(coupon is None)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Compare equal strings by value
# ==========================================
student = "Asha"
backup = "Asha"
print(student == backup)  # Use == for value comparisons.
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 5: Identity negation
# ==========================================
first = []
second = []
print(first is not second)
#
# OUTPUT:
# True
