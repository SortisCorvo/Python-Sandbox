favorite_languages = {
    'jen' : 'python',
    'sarah' : 'c',
    'edward' : 'rust',
    'phil' : 'python',
}

favorite_languages['Sorits'] = 'c++'

a = ['jen', 'edward']

for key in favorite_languages.keys ():
    print (f"Hi! {key}")
    if key in a:
        print (f"   {key}, thank you!")
    if key not in a:
        print (f"{key}, Please take the survey.")