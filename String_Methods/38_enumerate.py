word = "cat"
print(list(enumerate(word)))
# [(0, 'c'), (1, 'a'), (2, 't')]

code = "Q7"
print(list(enumerate(code, start=1)))
# [(1, 'Q'), (2, '7')]

day = "sun"
print(list(enumerate(day)))
# [(0, 's'), (1, 'u'), (2, 'n')]

tag = "OK"
print(list(enumerate(tag, start=5)))
# [(5, 'O'), (6, 'K')]

digit = "4"
print(list(enumerate(digit)))
# [(0, '4')]
