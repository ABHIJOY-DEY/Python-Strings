genre = input()
Flag1,Flag2 = False,True
if len(genre)>=5:
    Flag1 = True
Genre = genre.lower()
#print(Genre)
for i in Genre:
    if i not in 'abcdefghijklmnopqrstuvwxyz':
        Flag2 = False
if Flag1 == True and Flag2 == True:
    print(genre,"is a Valid string")
else:
    print(genre,"is a Invalid string")
