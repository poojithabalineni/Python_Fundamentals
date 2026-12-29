# Business Purpose: Generate an invoice using a calculated total.
# Error Explained: NameError occurs when code uses a variable name not defined.

try:
    print("Invoice total:", invoice_total)
except NameError as error:
    print("Error:", error)
    print("Calculate invoice_total before displaying the invoice.")
finally:
    print("Invoice operation completed.")

# Expected Output:
# Error: name 'invoice_total' is not defined
# Calculate invoice_total before displaying the invoice.
# Invoice operation completed.
