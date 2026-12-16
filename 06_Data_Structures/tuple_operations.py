# ==========================================
# EXAMPLE 1: Join tuple attendance records
# ==========================================
morning = ("Asha",)
evening = ("Maya",)
print(morning + evening)
#
# OUTPUT:
# ('Asha', 'Maya')

# ==========================================
# EXAMPLE 2: Repeat a tuple label
# ==========================================
labels = ("Paid",) * 3
print(labels)
#
# OUTPUT:
# ('Paid', 'Paid', 'Paid')

# ==========================================
# EXAMPLE 3: Check membership in a tuple
# ==========================================
shifts = ("morning", "evening")
print("evening" in shifts)
#
# OUTPUT:
# True

# ==========================================
# EXAMPLE 4: Find tuple length and index
# ==========================================
scores = (70, 85, 85)
print(len(scores), scores.index(85))
#
# OUTPUT:
# 3 1

# ==========================================
# EXAMPLE 5: Count repeated tuple values
# ==========================================
scores = (70, 85, 85)
print(scores.count(85))
#
# OUTPUT:
# 2
