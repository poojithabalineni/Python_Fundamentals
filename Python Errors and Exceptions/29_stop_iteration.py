# Business Purpose: Read available batch records one at a time.
# Error Explained: StopIteration occurs when next() is called on an exhausted iterator.

batch = iter(["Record 1"])

try:
    print("Next record:", next(batch))
    print("Next record:", next(batch))
except StopIteration:
    print("No more records are available.")
finally:
    print("Batch reading completed.")

# Expected Output:
# Next record: Record 1
# No more records are available.
# Batch reading completed.
