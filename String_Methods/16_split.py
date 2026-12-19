attendees = "Asha,Maya,Ravi"
print(attendees.split(","))
# ['Asha', 'Maya', 'Ravi']

sentence = "Practice Python daily"
print(sentence.split())
# ['Practice', 'Python', 'daily']

record = "name|Mina|score|92"
print(record.split("|", 2))
# ['name', 'Mina', 'score|92']

path = "home/user/docs"
print(path.split("/"))
# ['home', 'user', 'docs']

csv_row = "tea,coffee,water"
print(csv_row.split(",", 1))
# ['tea', 'coffee,water']
