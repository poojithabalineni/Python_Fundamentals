# Business Purpose: Find customer details using a customer ID.
# Error Explained: KeyError occurs when a dictionary key does not exist.

customers = {
    101: "Rahul",
    102: "Priya",
    103: "Amit"
}

try:
    customer_name = customers[105]
    print("Customer found:", customer_name)
except KeyError as error:
    print("Error: Customer ID", error, "was not found.")
    print("Please check the customer ID.")
else:
    print("Customer lookup completed successfully.")
finally:
    print("Customer management operation completed.")

# Expected Output:
# Error: Customer ID 105 was not found.
# Please check the customer ID.
# Customer management operation completed.
