filename = "report_final.pdf"
print(filename.startswith("report"))
# True

website = "https://example.com"
print(website.startswith("https://"))
# True

greeting = "Good afternoon"
print(greeting.startswith("good"))
# False

code = "ID-2048"
print(code.startswith("ID", 0, 3))
# True

path = "/home/reader/file.txt"
print(path.startswith("/home"))
# True
