# ==========================================
# EXAMPLE 1: Handle a missing product key
# ==========================================
cart = {"tea": 2}
try:
    print(cart["rice"])
except KeyError:
    print("Product is not in the cart")
#
# OUTPUT:
# Product is not in the cart

# ==========================================
# EXAMPLE 2: Handle an invalid number
# ==========================================
age_text = "twenty"
try:
    age = int(age_text)
except ValueError:
    print("Enter age using digits")
#
# OUTPUT:
# Enter age using digits

# ==========================================
# EXAMPLE 3: Handle division by zero
# ==========================================
balance = 500
people = 0
try:
    print(balance / people)
except ZeroDivisionError:
    print("People count must not be zero")
#
# OUTPUT:
# People count must not be zero

# ==========================================
# EXAMPLE 4: Keep the normal path simple
# ==========================================
score = 80
try:
    print(score + 5)
except TypeError:
    print("Score must be numeric")
#
# OUTPUT:
# 85

# ==========================================
# EXAMPLE 5: Catch only the expected error
# ==========================================
prices = [10, 20]
try:
    print(prices[3])
except IndexError:
    print("Price position does not exist")
#
# OUTPUT:
# Price position does not exist
