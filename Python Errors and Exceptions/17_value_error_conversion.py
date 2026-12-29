# Business Purpose: Validate a customer's account number.
# Error Explained: ValueError occurs when text cannot be converted to an integer.

account_text = "ABC123"

try:
    account_number = int(account_text)
except ValueError as error:
    print("Error:", error)
    print("Account number must contain digits only.")
else:
    print("Account number:", account_number)
finally:
    print("Account validation completed.")

# Expected Output:
# Error: invalid literal for int() with base 10: 'ABC123'
# Account number must contain digits only.
# Account validation completed.
