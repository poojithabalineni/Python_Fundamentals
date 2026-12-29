# Business Purpose: Add a course subject to a set.
# Error Explained: TypeError occurs when adding an unhashable list.

subjects = {"Math", "Science"}
new_subject = ["English"]

try:
    subjects.add(new_subject)
except TypeError as error:
    print("Error:", error)
    print("A subject must be a single text value.")
else:
    print("Updated subjects:", subjects)
finally:
    print("Subject update completed.")

# Expected Output:
# Error: unhashable type: 'list'
# A subject must be a single text value.
# Subject update completed.
