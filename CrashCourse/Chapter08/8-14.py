def TheCar (maker, model, **order):
    order['Maker'] = maker
    order['Model'] = model

    return order

car = TheCar ('subaru', 'outback', color = 'blue', tow_package = True)

for key, value in car.items ():
    print (f"{key} : {value}")