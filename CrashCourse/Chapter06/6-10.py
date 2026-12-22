favourite = {
    'Anna' : [2, 4, 7, 2, 4, 6],
    'Isa' : [24, 54, 23, 34, 35],
    'Luna' : [12, 34, 65, 34, 54],
    'Sara' : [87, 45, 43, 65, 2],
    'Leo' : [453, 464, 13, 54, 76],
}

for key in favourite.keys ():
    print (f"{key} like ", end = "")
    for numbers in favourite[key]:
        print (numbers, end = "" + ' ')
    print ('\n')