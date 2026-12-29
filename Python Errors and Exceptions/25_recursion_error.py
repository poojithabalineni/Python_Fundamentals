# Business Purpose: Process a countdown only while processing a valid request.
# Error Explained: RecursionError occurs when a function calls itself too deeply.

def count_forever():
    return count_forever()

try:
    count_forever()
except RecursionError as error:
    print("Error:", error)
    print("Add a stopping condition to the recursive function.")
finally:
    print("Countdown operation completed.")

# Expected Output:
# Error: maximum recursion depth exceeded
# Add a stopping condition to the recursive function.
# Countdown operation completed.
