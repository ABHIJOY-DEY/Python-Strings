str1 = input()
str2 = input()

s,S = "",""

for i in range(len(str1)):
    s = str1[i]+str2[i]
    S = S+s

print(S)
