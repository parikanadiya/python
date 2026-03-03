string = input("Enter a string : ")
i=0
while(string[i:]):
    if (string[i] >= 'A' and string[i] <= 'Z') or (string[i] >= 'a' and string[i] <= 'z') or (string[i] >= '0' and string[i]<= '9'):
        i = i + 1
    else:
        print(False)
        break
else:
    print(True,"Yes its alphanumeric")
        