people = ['andy', 'alice', 'tom']
message = "welcome!"

people.insert (0, "nike")
people.insert (2, "lona")
people.append ("sora")

print (f"{message} {people[0]}")
print (f"{message} {people[1]}")
print (f"{message} {people[2]}")
print (f"{message} {people[3]}")
print (f"{message} {people[4]}")
print (f"{message} {people[5]}")

print ("I'm sorry!")

sorry = people.pop (5)
print (f"{sorry}, I'm sorry!")
sorry = people.pop (4)
print (f"{sorry}, I'm sorry!")
sorry = people.pop (3)
print (f"{sorry}, I'm sorry!")
sorry = people.pop (2)
print (f"{sorry}, I'm sorry!")

print (f"{people[0]} {people[1]}, you are ok.")

del people[1]
del people[0]

print (f"there are {people}")