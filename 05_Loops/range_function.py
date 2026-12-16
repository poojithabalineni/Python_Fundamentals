# ==========================================
# EXAMPLE 1: Print numbers zero through four
# ==========================================
for number in range(5):
    print(number)
#
# OUTPUT:
# 0
# 1
# 2
# 3
# 4

# ==========================================
# EXAMPLE 2: Count student seats from one
# ==========================================
for seat in range(1, 4):
    print("Seat", seat)
#
# OUTPUT:
# Seat 1
# Seat 2
# Seat 3

# ==========================================
# EXAMPLE 3: Step through a schedule
# ==========================================
for hour in range(9, 13, 2):
    print(hour)
#
# OUTPUT:
# 9
# 11

# ==========================================
# EXAMPLE 4: Count backwards to an opening time
# ==========================================
for minute in range(3, 0, -1):
    print(minute)
#
# OUTPUT:
# 3
# 2
# 1

# ==========================================
# EXAMPLE 5: Remember the stop value is excluded
# ==========================================
print(list(range(2, 5)))  # range(2, 5) includes 2, 3, and 4.
#
# OUTPUT:
# [2, 3, 4]
