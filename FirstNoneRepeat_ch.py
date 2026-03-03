string=input("Enter a string: ")
first_none_repeat=None

for i in range(len(string)): #i=0,1,2,3,4,5,6,7,8,9......
    ch=string[i] 
    count=0 

    for j in range(len(string)): #j=0,1,2,3,4,5,6,7,8,9......
       if(string[j]==ch):#check every character of the string with ch and if it is found then increase count by 1
           count=count+1
        
    if(count==1):#if count is 1 then it means that ch is a non repeating character and we will break the loop and print ch as first non repeating character
     first_none_repeat=ch
     break #break immediately after finding the first non repeating character 

if(first_none_repeat):
   print("first none repeating character : ",first_none_repeat)
else:
   print("none of first repeating character")        
          