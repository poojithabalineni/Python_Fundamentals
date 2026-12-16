# ==========================================
# EXAMPLE 1: Find students in either class list
# ==========================================
morning = {"Asha", "Maya"}
evening = {"Maya", "Ravi"}
print(sorted(morning | evening))
#
# OUTPUT:
# ['Asha', 'Maya', 'Ravi']

# ==========================================
# EXAMPLE 2: Find students in both lists
# ==========================================
morning = {"Asha", "Maya"}
evening = {"Maya", "Ravi"}
print(sorted(morning & evening))
#
# OUTPUT:
# ['Maya']

# ==========================================
# EXAMPLE 3: Find students only in the morning list
# ==========================================
morning = {"Asha", "Maya"}
evening = {"Maya", "Ravi"}
print(sorted(morning - evening))
#
# OUTPUT:
# ['Asha']

# ==========================================
# EXAMPLE 4: Find non-overlapping attendees
# ==========================================
morning = {"Asha", "Maya"}
evening = {"Maya", "Ravi"}
print(sorted(morning ^ evening))
#
# OUTPUT:
# ['Asha', 'Ravi']

# ==========================================
# EXAMPLE 5: Update a set with more products
# ==========================================
stock = {"tea"}
stock.update(["rice", "oil"])
print(sorted(stock))
#
# OUTPUT:
# ['oil', 'rice', 'tea']
