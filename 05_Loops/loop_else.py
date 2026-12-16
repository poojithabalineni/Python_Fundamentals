# ==========================================
# EXAMPLE 1: Run else when every student is checked
# ==========================================
students = ["Asha", "Maya"]
for student in students:
    print(student)
else:
    print("Class list complete")
#
# OUTPUT:
# Asha
# Maya
# Class list complete

# ==========================================
# EXAMPLE 2: Skip else when a match breaks the loop
# ==========================================
codes = [101, 204, 305]
for code in codes:
    if code == 204:
        print("Code found")
        break
else:
    print("Code missing")
#
# OUTPUT:
# Code found

# ==========================================
# EXAMPLE 3: While loop else after normal completion
# ==========================================
attempts = 0
while attempts < 2:
    attempts += 1
else:
    print("Attempts finished")
#
# OUTPUT:
# Attempts finished

# ==========================================
# EXAMPLE 4: Else indicates a search found nothing
# ==========================================
names = ["Asha", "Dev"]
for name in names:
    if name == "Maya":
        print("Found")
        break
else:
    print("Not found")
#
# OUTPUT:
# Not found

# ==========================================
# EXAMPLE 5: Use loop else only when it improves clarity
# ==========================================
for item in ["paid"]:
    print(item)
else:
    print("No break occurred")  # The else belongs to the loop, not an if.
#
# OUTPUT:
# paid
# No break occurred
