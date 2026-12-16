# ==========================================
# EXAMPLE 1: Combine permission flags with AND
# ==========================================
read_flag = 0b1100
write_flag = 0b1010
print(read_flag & write_flag)
#
# OUTPUT:
# 8

# ==========================================
# EXAMPLE 2: Combine enabled flags with OR
# ==========================================
flags = 0b0100 | 0b0010
print(flags)
#
# OUTPUT:
# 6

# ==========================================
# EXAMPLE 3: Toggle a bit with XOR
# ==========================================
flags = 0b0101
print(flags ^ 0b0001)
#
# OUTPUT:
# 4

# ==========================================
# EXAMPLE 4: Shift a small value left
# ==========================================
print(3 << 1)  # Left shift by one place multiplies this positive value by two.
#
# OUTPUT:
# 6

# ==========================================
# EXAMPLE 5: Check the low bit
# ==========================================
number = 7
print(number & 1)  # A result of 1 means the integer is odd.
#
# OUTPUT:
# 1
