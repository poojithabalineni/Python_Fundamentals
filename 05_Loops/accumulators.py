# ==========================================
# EXAMPLE 1: Add shopping prices to a total
# ==========================================
prices = [20, 30, 50]
total = 0
for price in prices:
    total += price
print(total)
#
# OUTPUT:
# 100

# ==========================================
# EXAMPLE 2: Count students present
# ==========================================
statuses = ["present", "absent", "present"]
count = 0
for status in statuses:
    if status == "present":
        count += 1
print(count)
#
# OUTPUT:
# 2

# ==========================================
# EXAMPLE 3: Build a total salary figure
# ==========================================
salaries = [30000, 42000, 50000]
payroll = 0
for salary in salaries:
    payroll += salary
print(payroll)
#
# OUTPUT:
# 122000

# ==========================================
# EXAMPLE 4: Track remaining bank balance
# ==========================================
balance = 1000
withdrawals = [100, 250]
for amount in withdrawals:
    balance -= amount
print(balance)
#
# OUTPUT:
# 650

# ==========================================
# EXAMPLE 5: Calculate an average using a total and count
# ==========================================
scores = [70, 80, 90]
total = 0
for score in scores:
    total += score
print(total / len(scores))
#
# OUTPUT:
# 80.0
