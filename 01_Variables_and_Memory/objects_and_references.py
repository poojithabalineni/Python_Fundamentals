# ==========================================
# EXAMPLE 1: Two names can refer to one list
# ==========================================
cart = ["tea", "bread"]
alias = cart
print(cart is alias)
print(alias)
#
# OUTPUT:
# True
# ['tea', 'bread']

# ==========================================
# EXAMPLE 2: Changing a shared list through an alias
# ==========================================
attendance = ["Asha"]
record = attendance
record.append("Maya")
print(attendance)
#
# OUTPUT:
# ['Asha', 'Maya']

# ==========================================
# EXAMPLE 3: Names refer to objects, not boxes
# ==========================================
student_name = "Noah"
backup_name = student_name
print(student_name is backup_name)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Separate lists are separate objects
# ==========================================
first_cart = ["milk"]
second_cart = ["milk"]
print(first_cart == second_cart)
print(first_cart is second_cart)
#
# OUTPUT:
# True
# False

# ==========================================
# EXAMPLE 5: Rebinding one name does not rebind its alias
# ==========================================
balance = [100]
shared_balance = balance
balance = [200]
print(shared_balance)
print(balance)
#
# OUTPUT:
# [100]
# [200]
