# ==========================================
# EXAMPLE 1: Create a tuple of shift details
# ==========================================
shift = ("morning", 9, "Lab A")
print(shift)
#
# OUTPUT:
# ('morning', 9, 'Lab A')

# ==========================================
# EXAMPLE 2: Create a one-item tuple
# ==========================================
course = ("Python",)
print(course, type(course).__name__)  # The comma makes it a tuple.
#
# OUTPUT:
# ('Python',) tuple

# ==========================================
# EXAMPLE 3: Read an item from a tuple
# ==========================================
student = ("Maya", 21)
print(student[0])
#
# OUTPUT:
# Maya

# ==========================================
# EXAMPLE 4: Unpack tuple values
# ==========================================
name, score = ("Ravi", 88)
print(name, score)
#
# OUTPUT:
# Ravi 88

# ==========================================
# EXAMPLE 5: Tuples cannot be changed
# ==========================================
room = ("Lab A", 12)
print(room)  # Assigning room[0] raises TypeError.
#
# OUTPUT:
# ('Lab A', 12)
