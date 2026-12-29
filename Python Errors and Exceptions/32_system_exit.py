# Business Purpose: Explain application shutdown after a required configuration is missing.
# Error Explained: SystemExit is raised by sys.exit() when a program stops normally.

import sys

configuration_found = False

try:
    if not configuration_found:
        raise SystemExit("Configuration file is required")
except SystemExit as error:
    print("Application stopped:", error)
finally:
    print("Application shutdown cleanup completed.")

# Expected Output:
# Application stopped: Configuration file is required
# Application shutdown cleanup completed.
