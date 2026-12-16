# ==========================================
# EXAMPLE 1: Run else after successful conversion
# ==========================================
age_text = "21"
try:
    age = int(age_text)
except ValueError:
    print("Invalid age")
else:
    print("Age recorded:", age)
#
# OUTPUT:
# Age recorded: 21

# ==========================================
# EXAMPLE 2: Finally runs after a successful operation
# ==========================================
balance = 300
try:
    print(balance - 50)
finally:
    print("Transaction check complete")
#
# OUTPUT:
# 250
# Transaction check complete

# ==========================================
# EXAMPLE 3: Finally also runs after a handled error
# ==========================================
count = 0
try:
    print(10 / count)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Calculation ended")
#
# OUTPUT:
# Cannot divide by zero
# Calculation ended

# ==========================================
# EXAMPLE 4: Use else for the no-error path
# ==========================================
price_text = "45.5"
try:
    price = float(price_text)
except ValueError:
    print("Invalid price")
else:
    print("Price:", price)
#
# OUTPUT:
# Price: 45.5

# ==========================================
# EXAMPLE 5: Keep finally for cleanup-style actions
# ==========================================
status = "ready"
try:
    print(status)
finally:
    print("End of example")
#
# OUTPUT:
# ready
# End of example
