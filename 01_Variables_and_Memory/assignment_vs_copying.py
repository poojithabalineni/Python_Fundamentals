# ==========================================
# EXAMPLE 1: Assignment creates an alias for a list
# ==========================================
original = [1, 2]
assigned = original
assigned.append(3)
print(original)
#
# OUTPUT:
# [1, 2, 3]

# ==========================================
# EXAMPLE 2: A slice makes a shallow list copy
# ==========================================
original = ["pen", "book"]
copied = original[:]
copied.append("ruler")
print(original)
print(copied)
#
# OUTPUT:
# ['pen', 'book']
# ['pen', 'book', 'ruler']

# ==========================================
# EXAMPLE 3: The list copy method
# ==========================================
shopping = ["rice", "oil"]
backup = shopping.copy()
backup.append("salt")
print(shopping)
print(backup)
#
# OUTPUT:
# ['rice', 'oil']
# ['rice', 'oil', 'salt']

# ==========================================
# EXAMPLE 4: Copying an immutable number is unnecessary
# ==========================================
price = 50
new_price = price
new_price = 60
print(price, new_price)
#
# OUTPUT:
# 50 60

# ==========================================
# EXAMPLE 5: A shallow copy still shares nested items
# ==========================================
scores = [[80, 90]]
shallow_copy = scores.copy()
shallow_copy[0].append(100)
print(scores)  # Inner lists are shared by a shallow copy.
#
# OUTPUT:
# [[80, 90, 100]]
