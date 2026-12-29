# Exception handling in functions keeps reusable operations safe and clear.


def divide(total, people):
    try:
        result = total / people
    except ZeroDivisionError:
        print("Cannot divide when the people count is zero.")
        return None
    else:
        return result
    finally:
        print("Division attempt finished.")


print("Result:", divide(500, 5))
print("Result:", divide(500, 0))

# Expected output:
# Division attempt finished.
# Result: 100.0
# Cannot divide when the people count is zero.
# Division attempt finished.
# Result: None


def read_cart_price(cart, product_name):
    """Accept valid data and return a clear error message for invalid data."""
    try:
        price = cart[product_name]
        price = float(price)
    except KeyError:
        return "Product is missing"
    except (TypeError, ValueError):
        return "Product price is invalid"
    else:
        if price < 0:
            return "Product price cannot be negative"
        return "Price accepted: " + str(price)
    finally:
        print("Cart check finished for", product_name)


print(read_cart_price({"tea": "2.5"}, "tea"))
print(read_cart_price({"tea": "2.5"}, "rice"))
print(read_cart_price({"tea": "unknown"}, "tea"))

# Expected output:
# Cart check finished for tea
# Price accepted: 2.5
# Cart check finished for rice
# Product is missing
# Cart check finished for tea
# Product price is invalid
