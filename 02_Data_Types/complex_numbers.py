# ==========================================
# EXAMPLE 1: Creating a complex value
# ==========================================
signal = 3 + 4j
print(signal, type(signal).__name__)
#
# OUTPUT:
# (3+4j) complex

# ==========================================
# EXAMPLE 2: Reading real and imaginary parts
# ==========================================
measurement = 2 + 5j
print(measurement.real, measurement.imag)
#
# OUTPUT:
# 2.0 5.0

# ==========================================
# EXAMPLE 3: Adding complex values
# ==========================================
first = 1 + 2j
second = 3 + 4j
print(first + second)
#
# OUTPUT:
# (4+6j)

# ==========================================
# EXAMPLE 4: Multiplying complex values
# ==========================================
print((1 + 2j) * (2 + 1j))
#
# OUTPUT:
# 5j

# ==========================================
# EXAMPLE 5: Checking a complex number type
# ==========================================
value = complex(2, 3)
print(value)
#
# OUTPUT:
# (2+3j)
