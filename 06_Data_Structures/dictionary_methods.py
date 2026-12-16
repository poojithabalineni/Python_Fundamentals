# ==========================================
# EXAMPLE 1: Read an optional discount with get
# ==========================================
receipt = {"total": 450}
print(receipt.get("discount", 0))
#
# OUTPUT:
# 0

# ==========================================
# EXAMPLE 2: List dictionary keys and values
# ==========================================
employee = {"name": "Noah", "salary": 52000}
print(list(employee.keys()))
print(list(employee.values()))
#
# OUTPUT:
# ['name', 'salary']
# ['Noah', 52000]

# ==========================================
# EXAMPLE 3: Visit key-value pairs
# ==========================================
payment = {"cash": 200, "card": 300}
print(list(payment.items()))
#
# OUTPUT:
# [('cash', 200), ('card', 300)]

# ==========================================
# EXAMPLE 4: Update multiple account details
# ==========================================
account = {"owner": "Asha", "balance": 100}
account.update({"balance": 150, "active": True})
print(account)
#
# OUTPUT:
# {'owner': 'Asha', 'balance': 150, 'active': True}

# ==========================================
# EXAMPLE 5: Remove a key with pop
# ==========================================
student = {"name": "Maya", "temporary": True}
removed = student.pop("temporary")
print(removed, student)
#
# OUTPUT:
# True {'name': 'Maya'}
