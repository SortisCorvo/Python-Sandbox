river = {
    'The Nile' : 'Egypt, Sudan, South Sudan, Uganda, Ethiopia, Kenya, Tanzania, Rwanda, Burundi, DR Congo',
    'The Amazon' : 'Brazil, Peru, Colombia',
    'The Danube' : 'Germany, Austria, Slovakia, Hungary, Croatia, Serbia, Romania, Bulgaria, Moldova, Ukraine',
}

for key, value in river.items ():
    print (f"{key} runs through {value}")

print ('\n')

for name in river.keys ():
    print (name)

print ('\n')

for country in set (river.values ()):
    print (country)