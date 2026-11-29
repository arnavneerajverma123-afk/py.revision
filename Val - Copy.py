try:
    no=int(input('Enter a no.'))
    print("the no. entered is",no)
except ValueError as ex:
    print('Exception',ex)