# Assertions check internal assumptions and raise AssertionError when violated.


def calculate_average(total, student_count):
    # These checks help catch mistakes in the values used inside the function.
    assert isinstance(total, (int, float)), "Total must be numeric"
    assert isinstance(student_count, int), "Student count must be an integer"
    assert student_count > 0, "Student count must be positive"
    return total / student_count


try:
    print("Average:", calculate_average(180, 6))
    print("Average:", calculate_average(180, 0))
except AssertionError as error:
    print("Calculation error:", error)

# Expected output:
# Average: 30.0
# Calculation error: Student count must be positive


def valid_product_price(price):
    assert price >= 0, "Product price cannot be negative"
    return "Valid price: " + str(price)


for price in (25.5, -10):
    try:
        print(valid_product_price(price))
    except AssertionError as error:
        print("Validation error:", error)

# Expected output:
# Valid price: 25.5
# Validation error: Product price cannot be negative
