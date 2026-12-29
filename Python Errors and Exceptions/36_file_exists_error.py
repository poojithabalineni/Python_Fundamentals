# Business Purpose: Create a new customer export without overwriting a file.
# Error Explained: FileExistsError occurs when exclusive file creation finds an existing file.

import os
import tempfile

temporary_directory = tempfile.mkdtemp()
existing_file = os.path.join(temporary_directory, "customer_export.txt")

with open(existing_file, "w") as created_file:
    created_file.write("Customer export")

try:
    export_file = open(existing_file, "x")
except FileExistsError as error:
    print("Error:", error)
    print("Use a new file name or update the existing export.")
else:
    export_file.close()
finally:
    print("Customer export operation completed.")
    os.remove(existing_file)
    os.rmdir(temporary_directory)

# Expected Output:
# Error: [Errno 17] File exists: 'customer_export.txt'
# Use a new file name or update the existing export.
# Customer export operation completed.
