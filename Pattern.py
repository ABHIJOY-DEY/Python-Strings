import re
st = input()
pattern = r'\d+'
x = re.findall(pattern,st)
print(x)
