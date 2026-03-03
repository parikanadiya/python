s=input("enter a string : ")

word= ""
count=0

for ch in s:
    if ch==" ":      #find space and count the word count increment by 1 and reset the word variable to empty string
       count=count+1
    else:
        word=word+ch  #if the character is not space then add it to the word variable

if s !="":   #if the string is not empty then count the last word by incrementing the count by 1
    count=count+1

print("total number of words :",count)    



