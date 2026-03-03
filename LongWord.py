sentance=input("Enter a sentance: ")
long=""
current=""

for ch in sentance:
    if(ch!=" "): #ifch is not space then add it to current
        current=current+ch #add ch to current
    else:

        if(len(current)>len(long)):#check if current word is longer than long word then update long word
            long=current#assign current to long
            current=""    #reset current to empty string for next word

if(len(current)>len(long)):#after the loop ends we need to check one last time if current word is longer than long word because the last word of the sentance may be the longest word and it will not be checked inside the loop because there is no space after it
  long=current     

print("longest word :",long)
print("length of longest word",len(long))            