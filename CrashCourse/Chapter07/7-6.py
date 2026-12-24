total = 0
active = True

while active:
    money = 0
    age = input ("Please enter the age: " )

    if age == "quit":
        active = False
        break
    else:
        age = int (age)
    
    if age < 3:
        money = 0
    if age >= 3 and age < 12:
        money = 10
    if age >= 12:
        money = 15

    total += money
    print (f"Now you need {total}.")