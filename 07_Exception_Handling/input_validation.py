# ==========================================
# EXAMPLE 1: Validate age text from input
# ==========================================
# INPUT: 20
age_text = input()
try:
    age = int(age_text)
except ValueError:
    print("Enter age as a whole number")
else:
    print("Age accepted:", age)
#
# OUTPUT:
# Age accepted: 20

# ==========================================
# EXAMPLE 2: Reject a negative bank withdrawal
# ==========================================
# INPUT: 250
amount = float(input())
try:
    if amount < 0:
        raise ValueError("Withdrawal must not be negative")
except ValueError as error:
    print(error)
else:
    print("Withdrawal accepted:", amount)
#
# OUTPUT:
# Withdrawal accepted: 250.0

# ==========================================
# EXAMPLE 3: Validate a shopping quantity
# ==========================================
# INPUT: 3
quantity_text = input()
try:
    quantity = int(quantity_text)
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
except ValueError as error:
    print(error)
else:
    print("Quantity:", quantity)
#
# OUTPUT:
# Quantity: 3

# ==========================================
# EXAMPLE 4: Handle non-numeric price input
# ==========================================
# INPUT: 12.5
price_text = input()
try:
    price = float(price_text)
except ValueError:
    print("Enter a valid price")
else:
    print("Price:", price)
#
# OUTPUT:
# Price: 12.5

# ==========================================
# EXAMPLE 5: Check a simple registration status
# ==========================================
# INPUT: yes
status = input().strip()
if status in ("yes", "no"):
    print("Status accepted:", status)
else:
    print("Enter yes or no")
#
# OUTPUT:
# Status accepted: yes
