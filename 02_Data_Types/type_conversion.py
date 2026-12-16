# ==========================================
# EXAMPLE 1: Converting an age from text
# ==========================================
age_text = "20"
age = int(age_text)
print(age + 1)
#
# OUTPUT:
# 21

# ==========================================
# EXAMPLE 2: Converting a price to a float
# ==========================================
price = float("49.50")
print(price)
#
# OUTPUT:
# 49.5

# ==========================================
# EXAMPLE 3: Converting a number to text
# ==========================================
receipt_number = str(204)
print("Receipt " + receipt_number)
#
# OUTPUT:
# Receipt 204

# ==========================================
# EXAMPLE 4: Converting a value to boolean
# ==========================================
print(bool(0), bool(1))
#
# OUTPUT:
# False True

# ==========================================
# EXAMPLE 5: String input is not automatically numeric
# ==========================================
entered = "18"
print(entered + " years")  # Convert to int before numeric addition.
#
# OUTPUT:
# 18 years
