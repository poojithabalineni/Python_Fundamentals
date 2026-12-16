# ==========================================
# EXAMPLE 1: Append a new shopping item
# ==========================================
cart = ["rice"]
cart.append("oil")
print(cart)
#
# OUTPUT:
# ['rice', 'oil']

# ==========================================
# EXAMPLE 2: Extend with several attendees
# ==========================================
attendees = ["Asha"]
attendees.extend(["Maya", "Ravi"])
print(attendees)
#
# OUTPUT:
# ['Asha', 'Maya', 'Ravi']

# ==========================================
# EXAMPLE 3: Insert and remove a list item
# ==========================================
queue = ["Maya", "Ravi"]
queue.insert(0, "Asha")
queue.remove("Ravi")
print(queue)
#
# OUTPUT:
# ['Asha', 'Maya']

# ==========================================
# EXAMPLE 4: Pop the most recent cart item
# ==========================================
cart = ["tea", "bread"]
removed = cart.pop()
print(removed, cart)
#
# OUTPUT:
# bread ['tea']

# ==========================================
# EXAMPLE 5: Sort, reverse, count, and clear
# ==========================================
scores = [70, 90, 80]
scores.sort()
print(scores, scores.count(80))
scores.reverse()
print(scores)
scores.clear()
print(scores)
#
# OUTPUT:
# [70, 80, 90] 1
# [90, 80, 70]
# []
