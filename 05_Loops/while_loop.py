# ==========================================
# EXAMPLE 1: Count down to a class start
# ==========================================
minutes = 3
while minutes > 0:
    print(minutes)
    minutes -= 1
print("Start")
#
# OUTPUT:
# 3
# 2
# 1
# Start

# ==========================================
# EXAMPLE 2: Repeat until a target is reached
# ==========================================
registered = 0
while registered < 3:
    registered += 1
print(registered)
#
# OUTPUT:
# 3

# ==========================================
# EXAMPLE 3: Track a finite number of attempts
# ==========================================
attempts = 0
while attempts < 2:
    attempts += 1
    print("Attempt", attempts)
#
# OUTPUT:
# Attempt 1
# Attempt 2

# ==========================================
# EXAMPLE 4: Reduce a shopping quantity
# ==========================================
quantity = 3
while quantity > 0:
    print("Item left")
    quantity -= 1
#
# OUTPUT:
# Item left
# Item left
# Item left

# ==========================================
# EXAMPLE 5: Update the loop condition to avoid an infinite loop
# ==========================================
balance = 30
while balance > 0:
    balance -= 10
print(balance)  # A changing condition prevents an infinite loop.
#
# OUTPUT:
# 0
