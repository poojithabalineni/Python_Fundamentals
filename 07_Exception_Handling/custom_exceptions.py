# ==========================================
# EXAMPLE 1: Give a domain-specific payment error message
# ==========================================
paid = False
try:
    if not paid:
        raise ValueError("Banking practice: payment is still due")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Banking practice: payment is still due

# ==========================================
# EXAMPLE 2: Describe an invalid student score
# ==========================================
score = 120
try:
    if score > 100:
        raise ValueError("Student score cannot exceed 100")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Student score cannot exceed 100

# ==========================================
# EXAMPLE 3: Report an unavailable product
# ==========================================
stock = 0
try:
    if stock == 0:
        raise LookupError("Shopping practice: product is out of stock")
except LookupError as error:
    print(error)
#
# OUTPUT:
# Shopping practice: product is out of stock

# ==========================================
# EXAMPLE 4: Raise a clear registration rule message
# ==========================================
age = 16
try:
    if age < 18:
        raise ValueError("Registration requires age 18 or older")
except ValueError as error:
    print(error)
#
# OUTPUT:
# Registration requires age 18 or older

# ==========================================
# EXAMPLE 5: Understand the no-class constraint
# ==========================================
print("These examples customize built-in exception messages.")
print("A new exception type requires a class, excluded from this repository.")
#
# OUTPUT:
# These examples customize built-in exception messages.
# A new exception type requires a class, excluded from this repository.
