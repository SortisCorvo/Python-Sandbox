numbers = list (range (1, 1000001))
print (min (numbers))
print (max (numbers))
a = 1
for number in numbers:
    print (f"{a} + {number + 1} = {a + number + 1}")
    if number == 999999:
        break
    a = a + number + 1
