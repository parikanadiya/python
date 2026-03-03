num=int(input("enter any number :"))

even=0
odd=0
digit=0
temp=num

while temp>0:
  digit=temp%10
  
  if digit%2==0:
     even=even+1
  else:
     odd=odd+1

  temp=temp//10
 

print("sm of even number : ",even)
print("sum of odd number : ",odd)
