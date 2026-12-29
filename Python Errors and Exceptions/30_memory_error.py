# Business Purpose: Explain safe handling of a large report allocation.
# Error Explained: MemoryError occurs when Python cannot allocate required memory.

# MemoryError depends on available memory and should not be triggered by a
# deliberately huge allocation in a beginner assignment.

try:
    raise MemoryError("The requested report requires too much memory")
except MemoryError as error:
    print("Error:", error)
    print("Create a smaller report or release unused memory.")
finally:
    print("Report operation completed.")

# Expected Output:
# Error: The requested report requires too much memory
# Create a smaller report or release unused memory.
# Report operation completed.
