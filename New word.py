str1 = input()
str2  = input()
L = input()
R = input()

word = str1 + " " + str2
newword = ""

for i in word:
    if i == L:
        newword+=R
    else:
        newword+=i

print(newword)
