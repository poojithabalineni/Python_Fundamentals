# Advanced multiple exception handling with separate and grouped handlers.


def divide_scores(total_text, student_count_text):
    """Convert inputs and divide, while reporting each kind of error clearly."""
    try:
        total = int(total_text)
        student_count = int(student_count_text)
        average = total / student_count
    except ValueError:
        print("Both values must be whole numbers.")
    except ZeroDivisionError:
        print("The student count cannot be zero.")
    else:
        print("Class average:", average)


# Separate handlers keep each failure easy to understand.
divide_scores("180", "6")
divide_scores("unknown", "6")
divide_scores("180", "0")

# Expected output:
# Class average: 30.0
# Both values must be whole numbers.
# The student count cannot be zero.


def find_cart_total(cart, product_name):
    """Handle a missing product and invalid price as related input errors."""
    try:
        price = float(cart[product_name])
        if price < 0:
            raise ValueError("Negative prices are not allowed")
        print("Total for", product_name + ":", price)
    except (KeyError, ValueError, TypeError) as error:
        # One block handles several closely related, easy-to-check problems.
        if isinstance(error, KeyError):
            print("Product is not in the cart.")
        else:
            print("Invalid cart value:", error)


find_cart_total({"tea": 2.5}, "tea")
find_cart_total({"tea": 2.5}, "rice")
find_cart_total({"tea": "unknown"}, "tea")

# Expected output:
# Total for tea: 2.5
# Product is not in the cart.
# Invalid cart value: could not convert string to float: 'unknown'
