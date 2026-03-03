string=input("enter a string")
count=0
list=[]

for i in range(len(string)): #even index string print
    if i%2==0:
      list.append(string[i])
print(list)      