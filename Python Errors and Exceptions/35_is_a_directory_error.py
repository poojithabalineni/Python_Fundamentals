# Business Purpose: Open a saved report path as a text file.
# Error Explained: IsADirectoryError occurs when a directory is used as a file.

path = "."

try:
    report_file = open(path, "r")
except IsADirectoryError as error:
    print("Error:", error)
    print("Select a file name instead of a folder.")
else:
    report_file.close()
finally:
    print("Report file operation completed.")

# Expected Output:
# Error: [Errno 21] Is a directory: '.'
# Select a file name instead of a folder.
# Report file operation completed.
