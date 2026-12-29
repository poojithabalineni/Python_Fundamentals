# Business Purpose: Remove an unavailable color from a catalog.
# Error Explained: ValueError occurs when a list method cannot find the value.

colors = ["Red", "Blue", "Green"]

try:
    colors.remove("Yellow")
except ValueError as error:
    print("Error:", error)
    print("Yellow is not present in the color catalog.")
else:
    print("Updated colors:", colors)
finally:
    print("Catalog update completed.")

# Expected Output:
# Error: list.remove(x): x not in list
# Yellow is not present in the color catalog.
# Catalog update completed.
