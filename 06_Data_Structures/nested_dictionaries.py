# ==========================================
# EXAMPLE 1: Store a student record inside a class
# ==========================================
classroom = {"student": {"name": "Asha", "score": 91}}
print(classroom["student"]["name"])
#
# OUTPUT:
# Asha

# ==========================================
# EXAMPLE 2: Store an employee with a salary record
# ==========================================
employee = {"name": "Ravi", "pay": {"monthly": 50000, "currency": "INR"}}
print(employee["pay"]["monthly"])
#
# OUTPUT:
# 50000

# ==========================================
# EXAMPLE 3: Read a product inside a shopping order
# ==========================================
order = {"items": {"tea": 2, "rice": 1}}
print(order["items"]["tea"])
#
# OUTPUT:
# 2

# ==========================================
# EXAMPLE 4: Update a nested attendance value
# ==========================================
record = {"student": {"present_days": 18}}
record["student"]["present_days"] = 19
print(record)
#
# OUTPUT:
# {'student': {'present_days': 19}}

# ==========================================
# EXAMPLE 5: Keep nested dictionaries readable
# ==========================================
bank = {"account": {"owner": "Maya", "balance": 800}}
print(bank["account"]["owner"], bank["account"]["balance"])
#
# OUTPUT:
# Maya 800
