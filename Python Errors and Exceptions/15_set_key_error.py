# Business Purpose: Remove an enrolled student ID from a course.
# Error Explained: KeyError occurs here through set.remove() when a value is absent.

enrolled_students = {101, 102, 103}

try:
    enrolled_students.remove(105)
except KeyError as error:
    print("Error: Student ID", error, "is not enrolled.")
else:
    print("Updated students:", enrolled_students)
finally:
    print("Enrollment update completed.")

# Expected Output:
# Error: Student ID 105 is not enrolled.
# Enrollment update completed.
