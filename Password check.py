str = input()
Flag1,Flag2,Flag3,Flag4,Flag5 = False,False,False,False,False

if len(str)>=8:
    Flag1 = True

for i in str:
    if i in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        Flag2 = True
    elif i in 'abcdefghijklmnopqrstuvwxyz':
        Flag3 = True
    elif i in '0123456789':
        Flag4 = True
    else:
        Flag5 = True

if Flag1 and Flag2 and Flag3 and Flag4 and Flag5:
    print("The password is strong")
else:
    print("The password is not strong")
