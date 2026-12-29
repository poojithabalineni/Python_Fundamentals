# Business Purpose: Validate a student's registration code by position.
# Error Explained: IndexError occurs when a position is outside a string length.

registration_code = "STU-101"

try:
    last_character = registration_code[20]
    print("Character:", last_character)
except IndexError as error:
    print("Error:", error)
    print("Please enter a valid registration code.")
else:
    print("Registration code checked successfully.")
finally:
    print("Registration validation completed.")

# Expected Output:
# Error: string index out of range
# Please enter a valid registration code.
# Registration validation completed.
