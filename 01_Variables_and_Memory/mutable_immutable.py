# ==========================================
# EXAMPLE 1: A list is mutable
# ==========================================
attendance = ["Ria"]
attendance.append("Dev")
print(attendance)
#
# OUTPUT:
# ['Ria', 'Dev']

# ==========================================
# EXAMPLE 2: A string is immutable
# ==========================================
name = "Mia"
name = name + " Chen"
print(name)  # A new string is created; the original is unchanged.
#
# OUTPUT:
# Mia Chen

# ==========================================
# EXAMPLE 3: A tuple is immutable
# ==========================================
shift = ("morning", 9)
print(shift)  # Tuple items cannot be reassigned.
#
# OUTPUT:
# ('morning', 9)

# ==========================================
# EXAMPLE 4: A dictionary is mutable
# ==========================================
account = {"balance": 100}
account["balance"] = 150
print(account)
#
# OUTPUT:
# {'balance': 150}

# ==========================================
# EXAMPLE 5: Integers are immutable values
# ==========================================
balance = 10
new_balance = balance + 5
print(balance, new_balance)
#
# OUTPUT:
# 10 15
