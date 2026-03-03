string=input("enter any string : ")

used=""

for i in range(len(string)): #outer loop will run for every character of the string
    ch=string[i] #ch will store the current character of the string which we want to count its frequency

    found=False
    for k in range(len(used)):#check if ch is already counted or not
        if used[k]==ch:#if ch is already counted then skip counting and move to next character
          found=True
          break

    if found: #if ch is already counted then skip counting and move to next character
       continue

    count=0
    for j in range(len(string)): #every time we get a new character we will count its frequency by comparing it with every character of the string
       if(string[j]==ch):
          count=count+1   #if ch is found in the string then increase count by 1
    print(ch,"=",count)
    used=used+ch       #add ch to used string so that we can skip counting it again in future iterations