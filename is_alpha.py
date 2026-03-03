string = input("Enter a string : ")

i = 0
while(string[i:]):
    if (string[i] >= 'A' and string[i] <= 'Z') or (string[i] >= 'a' and string[i] <= 'z'):
        i = i + 1

    else:
        break
else:
    print("Yes its alpha")