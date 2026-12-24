sandwich_orders = ['BLT', 'Reuben', 'pastrami', 'Rachel', 'pastrami', 'Sloppy Joe', 'pastrami', 'Toastie', 'pastrami', 'Gyro']

print ("We're out of pastrami in our shop.")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove ('pastrami')
    # remove 按值删除元素

for sandwich in sandwich_orders:
    print (f"Now we have {sandwich} sandwich.")