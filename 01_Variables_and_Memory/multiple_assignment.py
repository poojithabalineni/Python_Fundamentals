# ==========================================
# EXAMPLE 1: Assigning values to several names
# ==========================================
name, age, city = "Asha", 21, "Pune"
print(name, age, city)
#
# OUTPUT:
# Asha 21 Pune

# ==========================================
# EXAMPLE 2: Assigning one value to several names
# ==========================================
morning, evening = "Open", "Open"
print(morning, evening)
#
# OUTPUT:
# Open Open

# ==========================================
# EXAMPLE 3: Swapping two values
# ==========================================
cash, card = 100, 500
cash, card = card, cash
print(cash, card)
#
# OUTPUT:
# 500 100

# ==========================================
# EXAMPLE 4: Unpacking registration details
# ==========================================
student, course = ("Ishan", "Python")
print(student, course)
#
# OUTPUT:
# Ishan Python

# ==========================================
# EXAMPLE 5: Matching the number of values
# ==========================================
left, right = 10, 20
print(left, right)  # Mismatched counts raise ValueError.
#
# OUTPUT:
# 10 20
