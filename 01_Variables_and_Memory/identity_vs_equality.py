# ==========================================
# EXAMPLE 1: Equality compares list contents
# ==========================================
a = [1, 2]
b = [1, 2]
print(a == b)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 2: Identity checks whether it is the same object
# ==========================================
a = [1, 2]
b = [1, 2]
print(a is b)
#
# OUTPUT:
# False

# ==========================================
# EXAMPLE 3: An alias has the same identity
# ==========================================
basket = ["apples"]
other_name = basket
print(basket is other_name)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Compare values rather than identities
# ==========================================
price_one = 25
price_two = 25
print(price_one == price_two)  # Use == to compare values.
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 5: None is commonly checked with is
# ==========================================
coupon = None
print(coupon is None)
#
# OUTPUT:
# True
