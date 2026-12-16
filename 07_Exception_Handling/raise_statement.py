# ==========================================
# EXAMPLE 1: Reject a negative withdrawal
# ==========================================
withdrawal = -50
try:
    if withdrawal < 0:
        raise ValueError("Withdrawal cannot be negative")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Withdrawal cannot be negative

# ==========================================
# EXAMPLE 2: Reject an empty registration name
# ==========================================
name = ""
try:
    if not name:
        raise ValueError("Name is required")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Name is required

# ==========================================
# EXAMPLE 3: Reject a zero attendance denominator
# ==========================================
present = 18
total = 0
try:
    if total == 0:
        raise ZeroDivisionError("Total days must be positive")
    print(present / total)
except ZeroDivisionError as error:
    print(error)
#
# OUTPUT:
# Total days must be positive

# ==========================================
# EXAMPLE 4: Raise a clear price validation error
# ==========================================
price = -10
try:
    if price < 0:
        raise ValueError("Price cannot be negative")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Price cannot be negative

# ==========================================
# EXAMPLE 5: Raise only when an input violates a rule
# ==========================================
age = 17
try:
    if age < 18:
        raise ValueError("Registration requires age 18 or older")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Registration requires age 18 or older
