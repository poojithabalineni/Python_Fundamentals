# Business Purpose: Convert a student's age entered as text.
# Error Explained: ValueError occurs when text has no valid numeric form.

age_text = "nineteen"

try:
    age = int(age_text)
except ValueError as error:
    print("Error:", error)
    print("Please enter the age using digits.")
else:
    print("Age accepted:", age)
finally:
    print("Age validation completed.")

# Expected Output:
# Error: invalid literal for int() with base 10: 'nineteen'
# Please enter the age using digits.
# Age validation completed.
