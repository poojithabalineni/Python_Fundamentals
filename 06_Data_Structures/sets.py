# ==========================================
# EXAMPLE 1: Create a set of unique attendees
# ==========================================
attendees = {"Asha", "Maya", "Asha"}
print(sorted(attendees))  # Sets remove duplicates and do not guarantee display order.
#
# OUTPUT:
# ['Asha', 'Maya']

# ==========================================
# EXAMPLE 2: Build a set from a list
# ==========================================
products = set(["tea", "tea", "rice"])
print(sorted(products))
#
# OUTPUT:
# ['rice', 'tea']

# ==========================================
# EXAMPLE 3: Add an item to a set
# ==========================================
registered_ids = {101, 102}
registered_ids.add(103)
print(sorted(registered_ids))
#
# OUTPUT:
# [101, 102, 103]

# ==========================================
# EXAMPLE 4: Remove a known item safely
# ==========================================
cart = {"soap", "rice"}
cart.discard("soap")
print(sorted(cart))
#
# OUTPUT:
# ['rice']

# ==========================================
# EXAMPLE 5: Sets contain unique hashable values
# ==========================================
room_numbers = {2, 1, 2}
print(len(room_numbers))
#
# OUTPUT:
# 2
