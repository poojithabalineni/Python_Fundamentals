# ==========================================
# EXAMPLE 1: Check registration before payment
# ==========================================
registered = True
paid = True
if registered:
    if paid:
        print("Seat confirmed")
    else:
        print("Payment required")
else:
    print("Register first")
#
# OUTPUT:
# Seat confirmed

# ==========================================
# EXAMPLE 2: Check an employee shift and arrival
# ==========================================
scheduled = True
arrival_minute = 7
if scheduled:
    if arrival_minute <= 8:
        print("Ready for shift")
    else:
        print("Late arrival")
else:
    print("No shift today")
#
# OUTPUT:
# Ready for shift

# ==========================================
# EXAMPLE 3: Check balance before purchase
# ==========================================
balance = 900
price = 650
if balance > 0:
    if balance >= price:
        print("Purchase approved")
    else:
        print("Not enough funds")
#
# OUTPUT:
# Purchase approved

# ==========================================
# EXAMPLE 4: Check attendance before an exam
# ==========================================
attendance = 80
if attendance >= 75:
    if attendance >= 90:
        print("Excellent attendance")
    else:
        print("Eligible for exam")
else:
    print("Not eligible")
#
# OUTPUT:
# Eligible for exam

# ==========================================
# EXAMPLE 5: Nested checks can be simplified carefully
# ==========================================
stock = 5
if stock > 0:
    if stock >= 3:
        print("Order can be filled")
#
# OUTPUT:
# Order can be filled
