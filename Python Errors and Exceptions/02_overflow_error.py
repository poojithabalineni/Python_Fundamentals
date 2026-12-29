# Business Purpose: Calculate compound growth for an investment.
# Error Explained: OverflowError occurs when a numeric result is too large.

initial_amount = 10.0
growth_factor = 1000

try:
    final_amount = initial_amount ** growth_factor
except OverflowError as error:
    print("Error: The investment value is outside the supported range.")
else:
    print("Investment value:", final_amount)
finally:
    print("Investment calculation completed.")

# Expected Output:
# Error: The investment value is outside the supported range.
# Investment calculation completed.
