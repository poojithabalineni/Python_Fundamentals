# ==========================================
# EXAMPLE 1: Create a student record
# ==========================================
student = {"name": "Asha", "age": 20}
print(student)
#
# OUTPUT:
# {'name': 'Asha', 'age': 20}

# ==========================================
# EXAMPLE 2: Read a bank balance by key
# ==========================================
account = {"owner": "Ravi", "balance": 2500}
print(account["balance"])
#
# OUTPUT:
# 2500

# ==========================================
# EXAMPLE 3: Update an employee salary
# ==========================================
employee = {"name": "Maya", "salary": 45000}
employee["salary"] = 48000
print(employee)
#
# OUTPUT:
# {'name': 'Maya', 'salary': 48000}

# ==========================================
# EXAMPLE 4: Add a registration status
# ==========================================
record = {"student": "Dev"}
record["registered"] = True
print(record)
#
# OUTPUT:
# {'student': 'Dev', 'registered': True}

# ==========================================
# EXAMPLE 5: Check whether a key exists
# ==========================================
receipt = {"number": 204}
print("number" in receipt)
#
# OUTPUT:
# True
