def make_album (singer, album, number = None):
    Album = {}

    if number != None:
        songs = {}
        songs[album] = number
        Album[singer] = songs

        return Album

    Album[singer] = album

    return Album

begin = True

while begin:
    Singer = input ("Please enter the singer: ")
    
    if Singer == "quit":
        begin = False
        break
    
    The_album = input ("Please enter the album: ")
    The_number = input ("Please enter the number of songs: ")

    ALbum = {}

    if not The_number:
        ALbum = make_album (Singer, The_album)
    else:
        ALbum = make_album (Singer, The_album, The_number)

    print (ALbum)
    print ('\n')