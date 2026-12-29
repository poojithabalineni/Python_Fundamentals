# Business Purpose: Explain a general operating-system operation failure.
# Error Explained: OSError is a parent of several file and OS-specific exceptions.
# The specific subclasses such as FileNotFoundError are preferred in real code.

try:
    raise OSError("The operating system could not complete the backup")
except OSError as error:
    print("Error:", error)
else:
    print("Backup completed.")
finally:
    print("Backup operation completed.")

# Expected Output:
# Error: The operating system could not complete the backup
# Backup operation completed.
