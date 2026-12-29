# Business Purpose: Explain a syntax error found in an invoice condition.
# Error Explained: SyntaxError occurs when Python cannot understand the source code.

# Invalid source example:
# if invoice_total > 1000
#     apply_discount()

# Valid source example:
if 1500 > 1000:
    print("Discount applied.")

# Expected Output:
# Discount applied.
