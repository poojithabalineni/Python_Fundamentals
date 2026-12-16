# ==========================================
# EXAMPLE 1: Removing extra outer spaces
# ==========================================
name = "  Asha  "
print(name.strip())
#
# OUTPUT:
# Asha

# ==========================================
# EXAMPLE 2: Making a registration code uppercase
# ==========================================
code = "py-101"
print(code.upper())
#
# OUTPUT:
# PY-101

# ==========================================
# EXAMPLE 3: Replacing a product name
# ==========================================
receipt = "Tea 40"
print(receipt.replace("Tea", "Coffee"))
#
# OUTPUT:
# Coffee 40

# ==========================================
# EXAMPLE 4: Splitting a list of attendees
# ==========================================
attendees = "Asha,Maya,Ravi"
print(attendees.split(","))
#
# OUTPUT:
# ['Asha', 'Maya', 'Ravi']

# ==========================================
# EXAMPLE 5: Checking a numeric string
# ==========================================
pin = "2048"
print(pin.isdigit())
#
# OUTPUT:
# True
