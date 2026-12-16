# ==========================================
# EXAMPLE 1: Take part of a student list
# ==========================================
students = ["Asha", "Maya", "Ravi", "Dev"]
print(students[1:3])
#
# OUTPUT:
# ['Maya', 'Ravi']

# ==========================================
# EXAMPLE 2: Copy a list with a full slice
# ==========================================
cart = ["tea", "rice"]
backup = cart[:]
backup.append("oil")
print(cart, backup)
#
# OUTPUT:
# ['tea', 'rice'] ['tea', 'rice', 'oil']

# ==========================================
# EXAMPLE 3: Copy a list with copy
# ==========================================
scores = [70, 80]
new_scores = scores.copy()
new_scores[0] = 100
print(scores, new_scores)
#
# OUTPUT:
# [70, 80] [100, 80]

# ==========================================
# EXAMPLE 4: Use a step to select alternating values
# ==========================================
prices = [10, 20, 30, 40, 50]
print(prices[::2])
#
# OUTPUT:
# [10, 30, 50]

# ==========================================
# EXAMPLE 5: Nested items remain shared in a shallow copy
# ==========================================
records = [["Asha", 90]]
copy_of_records = records.copy()
copy_of_records[0][1] = 95
print(records)  # A shallow copy does not copy inner lists.
#
# OUTPUT:
# [['Asha', 95]]
