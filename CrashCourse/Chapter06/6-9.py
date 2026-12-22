favourite_places = {
    'Sortis' : ['Valdris', 'Roma', 'Londrno'],
    'Isa' : ['Beijing', 'Shanghai', 'Tianjin'],
    'Nohn' : ['Guangdong', 'Henan', 'Dongjing'],
}

for key in favourite_places.keys ():
    for place in favourite_places[key]:
        print (f"{key} like {place}")
    print ('\n')