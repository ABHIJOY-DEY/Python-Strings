string = input()
start = int(input())
end = int(input())

if start<=end:
    print(string[start:end+1])
else:
    print("Invalid start and end positions")
