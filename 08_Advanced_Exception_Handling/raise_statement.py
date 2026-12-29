# Advanced raise usage with validation and helpful error messages.


def withdraw(balance, amount):
    """Raise a standard exception when a business rule is broken."""
    if amount < 0:
        raise ValueError("Withdrawal cannot be negative")
    if amount > balance:
        raise ValueError("Withdrawal exceeds the account balance")
    return balance - amount


try:
    print("New balance:", withdraw(500, 100))
except ValueError as error:
    print("Withdrawal error:", error)

try:
    print("New balance:", withdraw(500, 700))
except ValueError as error:
    print("Withdrawal error:", error)

# Expected output:
# New balance: 400
# Withdrawal error: Withdrawal exceeds the account balance


def validate_registration(age_text, name):
    """Convert input and raise for separate invalid registration conditions."""
    try:
        age = int(age_text)
    except ValueError:
        raise ValueError("Age must contain digits") from None

    if not name:
        raise ValueError("Name is required")
    if age < 18:
        raise ValueError("Registration requires age 18 or older")
    return name + " is registered"


for age_text, name in (("22", "Pooja"), ("unknown", "Ravi"), ("16", "Sam")):
    try:
        print(validate_registration(age_text, name))
    except ValueError as error:
        print("Registration error:", error)

# Expected output:
# Pooja is registered
# Registration error: Age must contain digits
# Registration error: Registration requires age 18 or older
