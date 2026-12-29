# Business Purpose: Read an academic rank from a fixed tuple.
# Error Explained: IndexError occurs when a tuple position does not exist.

rank_names = ("Gold", "Silver")

try:
    rank = rank_names[5]
except IndexError as error:
    print("Error:", error)
    print("The rank position is outside the available list.")
else:
    print("Rank:", rank)
finally:
    print("Rank lookup completed.")

# Expected Output:
# Error: tuple index out of range
# The rank position is outside the available list.
# Rank lookup completed.
