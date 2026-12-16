# ==========================================
# EXAMPLE 1: Handle invalid text and zero division
# ==========================================
value = "0"
try:
    print(100 / int(value))
except ValueError:
    print("Enter a whole number")
except ZeroDivisionError:
    print("Divisor cannot be zero")
#
# OUTPUT:
# Divisor cannot be zero

# ==========================================
# EXAMPLE 2: Use one handler for related conversion errors
# ==========================================
age_text = "unknown"
try:
    age = int(age_text)
except (ValueError, TypeError):
    print("Age must be valid numeric text")
#
# OUTPUT:
# Age must be valid numeric text

# ==========================================
# EXAMPLE 3: Handle missing key and invalid value separately
# ==========================================
record = {"balance": "many"}
try:
    print(float(record["balance"]))
except KeyError:
    print("Balance is missing")
except ValueError:
    print("Balance is not numeric")
#
# OUTPUT:
# Balance is not numeric

# ==========================================
# EXAMPLE 4: Use a base exception only when appropriate
# ==========================================
amount = "bad"
try:
    amount = float(amount)
except (ValueError, TypeError):
    print("Amount must be numeric")
#
# OUTPUT:
# Amount must be numeric

# ==========================================
# EXAMPLE 5: Avoid a bare except
# ==========================================
items = ["bread"]
try:
    print(items[1])
except IndexError:
    print("No item at that position")  # Specific handlers make errors understandable.
#
# OUTPUT:
# No item at that position
