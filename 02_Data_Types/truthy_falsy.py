# ==========================================
# EXAMPLE 1: An empty list is falsy
# ==========================================
cart = []
print(bool(cart))
#
# OUTPUT:
# False

# ==========================================
# EXAMPLE 2: A non-empty list is truthy
# ==========================================
cart = ["milk"]
print(bool(cart))
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 3: Zero and non-zero integers
# ==========================================
print(bool(0), bool(4))
#
# OUTPUT:
# False True

# ==========================================
# EXAMPLE 4: Empty and non-empty strings
# ==========================================
print(bool(""), bool("paid"))
#
# OUTPUT:
# False True

# ==========================================
# EXAMPLE 5: Using truthiness for an optional note
# ==========================================
note = ""
if note:
    print("Note added")
else:
    print("No note")
#
# OUTPUT:
# No note
