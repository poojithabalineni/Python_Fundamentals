# Business Purpose: Explain generator cleanup when processing is cancelled.
# Error Explained: GeneratorExit is raised internally when generator.close() is called.

def log_download():
    try:
        yield "Download started"
    finally:
        print("Download resources cleaned up.")

download = log_download()
print(next(download))
download.close()

# Expected Output:
# Download started
# Download resources cleaned up.
