total = 0

while True:
    money = 0
    age = int (input ("Please enter the age: " ))
    
    if age < 3:
        money = 0
    if age >= 3 and age < 12:
        money = 10
    if age >= 12:
        money = 15

    total += money
    print (f"Now you need {total}.")