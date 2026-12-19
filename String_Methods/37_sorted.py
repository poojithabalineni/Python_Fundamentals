word = "cab"
print(sorted(word))
# ['a', 'b', 'c']

digits = "94120"
print(sorted(digits))
# ['0', '1', '2', '4', '9']

letters = "python"
print(sorted(letters, reverse=True))
# ['y', 't', 'p', 'o', 'n', 'h']

colors = "blue"
print("".join(sorted(colors)))
# belu

mixed = "bA3"
print(sorted(mixed))
# ['3', 'A', 'b']
