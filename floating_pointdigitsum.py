num=input("enter any floating number ")   #11.11  1+1+1+1
                                          # ans is 4

sum=0

for ch in num:
  if ch !='.':
     sum=sum+int(ch)
print("sum of digit: ",sum)
     