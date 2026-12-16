# ==========================================
# EXAMPLE 1: Assign a score grade
# ==========================================
score = 84
if score >= 90:
    print("Grade A")
elif score >= 75:
    print("Grade B")
else:
    print("Keep practising")
#
# OUTPUT:
# Grade B

# ==========================================
# EXAMPLE 2: Choose a salary band
# ==========================================
salary = 52000
if salary < 30000:
    print("Entry level")
elif salary < 60000:
    print("Mid level")
else:
    print("Senior level")
#
# OUTPUT:
# Mid level

# ==========================================
# EXAMPLE 3: Select a shopping delivery charge
# ==========================================
total = 800
if total >= 1000:
    print("Free delivery")
elif total >= 500:
    print("Delivery: 50")
else:
    print("Delivery: 100")
#
# OUTPUT:
# Delivery: 50

# ==========================================
# EXAMPLE 4: Classify attendance percentage
# ==========================================
attendance = 92
if attendance >= 95:
    print("Excellent")
elif attendance >= 75:
    print("Allowed")
else:
    print("Attendance warning")
#
# OUTPUT:
# Allowed

# ==========================================
# EXAMPLE 5: Handle an unrecognized status
# ==========================================
status = "pending"
if status == "paid":
    print("Receipt ready")
elif status == "pending":
    print("Awaiting payment")
else:
    print("Check status")
#
# OUTPUT:
# Awaiting payment
