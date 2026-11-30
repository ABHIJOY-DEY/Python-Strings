name = input()
surname = input()
pos = input()
company = input()

email = ""
if pos == "admin":
    email = name[0]+surname+"@"+pos+"."+company+".com"
else:
    email = name[0]+surname+"@"+company+".com"

print(email)
